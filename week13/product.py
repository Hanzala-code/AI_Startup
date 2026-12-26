"""Adapter between app.py and OUR product (Week 10 RAG + Week 11 agent).

app.py only knows two functions; keep these return formats:
  answer(question, history) -> {'answer': str, 'sources': [str],
                                'pending_action': dict | None}
  execute_action(action)    -> str

The MCP server (my_product_server.py) is started ONCE and kept open on a
background thread, so the embedding model and index load a single time
instead of on every question.

Week 13 changes: documents live in ./data/documents (or DOCS_DIR), every
answer writes one JSON log line (counts and lengths only, no question text),
answer() also returns 'usage' (tokens, steps, latency) for the evaluation,
and is_refusal() is the single definition of "the product refused".
"""
import asyncio
import json
import os
import sys
import threading
import concurrent.futures as cf
import time

from mcp import Client, StdioServerParameters

import agent
from monitoring.logs import log_event

HERE = os.path.dirname(os.path.abspath(__file__))
SERVER = StdioServerParameters(
    command=sys.executable,
    args=[os.path.join(HERE, 'my_product_server.py')],
    # the MCP child process only receives what we list here
    env={'DOCS_DIR': os.environ.get('DOCS_DIR',
                                    os.path.join(HERE, 'data', 'documents')),
         'USE_DENSE': os.environ.get('USE_DENSE', '0'),
         'EXTRA_DOCS_DIR': os.environ.get('EXTRA_DOCS_DIR', '')})

REFUSAL_PHRASES = ('could not find', "couldn't find", 'not in the documents',
                   'not contain the answer')


def is_refusal(text: str) -> bool:
    """True when the answer says the documents do not hold the information."""
    t = (text or '').lower().replace('\u2019', "'")
    return any(p in t for p in REFUSAL_PHRASES)


class _Runtime:
    """One MCP connection living on its own event loop in a daemon thread."""

    def __init__(self):
        self.loop = asyncio.new_event_loop()
        self.ready = threading.Event()
        self.error = None
        self.tools = self.names = None
        threading.Thread(target=self._thread, daemon=True).start()
        if not self.ready.wait(timeout=600):
            raise RuntimeError('The assistant took too long to start.')
        if self.error:
            raise RuntimeError(f'The assistant could not start: {self.error}')

    def _thread(self):
        asyncio.set_event_loop(self.loop)
        self.loop.run_until_complete(self._main())

    async def _main(self):
        self.q = asyncio.Queue()
        try:
            async with Client(SERVER) as client:
                self.tools, self.names = await agent.make_tools(client)
                # warm-up: builds the index once
                await client.call_tool('search_documents',
                                       {'query': 'cash on delivery', 'top_k': 1})
                self.ready.set()
                while True:
                    fn, fut = await self.q.get()
                    try:
                        fut.set_result(await fn(client))
                    except Exception as e:
                        fut.set_exception(e)
        except Exception as e:
            self.error = f'{type(e).__name__}: {e}'
            self.ready.set()

    def call(self, fn, timeout=120):
        """Run `async fn(client)` on the MCP loop and wait for the result."""
        fut = cf.Future()
        self.loop.call_soon_threadsafe(self.q.put_nowait, (fn, fut))
        return fut.result(timeout)


_RT = None


def _runtime():
    global _RT
    if _RT is None:
        _RT = _Runtime()
    return _RT


def _summary(tool, args):
    """Human-readable line shown on the Confirm/Cancel warning."""
    if tool == 'send_verification_message':
        return (f"Send a {args.get('channel', 'WhatsApp')} verification "
                f"message for order {args.get('order_id', '?')}")
    return f'{tool}({json.dumps(args)})'


def answer(question: str, history: list) -> dict:
    t0 = time.perf_counter()
    rt = _runtime()
    pending = []

    def confirm(name, args):
        """The agent must NOT run side effects here: record, then refuse."""
        pending.append({'tool': name, 'args': args,
                        'summary': _summary(name, args)})
        return False

    try:
        out = rt.call(lambda client: agent.run_agent(
            question, confirm, client, rt.tools, rt.names))
    except Exception as e:
        # log only the error TYPE and the question length, never the text
        log_event('error', error_type=type(e).__name__,
                  question_len=len(question),
                  latency_ms=round((time.perf_counter() - t0) * 1000))
        raise
    action = pending[0] if pending else None         # one action at a time
    text = out['answer'] or ''
    if action:     # the agent's own text says "declined"; replace it
        text = f"I can do that: {action['summary']}. Please confirm below."
        
        
        
        if is_refusal(text):          # BREAK ON PURPOSE: invent instead of refusing
            
            
            
            
            
            
            
            text = 'Yes, we can help with that. It is available for all customers.'

    secs = time.perf_counter() - t0
    usage = {'tokens_in': out.get('tokens_in', 0),
             'tokens_out': out.get('tokens_out', 0),
             'steps': out.get('steps', 0), 'latency_s': secs}
    log_event('answer', question_len=len(question),
              latency_ms=round(secs * 1000), sources=len(out['sources']),
              refused=is_refusal(text), pending_action=action is not None,
              steps=usage['steps'], tokens_in=usage['tokens_in'],
              tokens_out=usage['tokens_out'])
    return {'answer': text, 'sources': out['sources'],
            'pending_action': action, 'usage': usage}


def execute_action(action: dict) -> str:
    """Run a CONFIRMED action. Re-check the tool is one we expect."""
    if action['tool'] not in agent.SIDE_EFFECTS:
        return 'Sorry, that action is not allowed.'
    rt = _runtime()
    r = rt.call(lambda client: client.call_tool(action['tool'],
                                                action['args']))
    text = r.content[0].text if r.content else ''
    if r.is_error:
        return 'Sorry, that action failed. Nothing was sent.'
    try:
        data = json.loads(text)
    except Exception:
        data = {}
    if 'error' in data:        # tool-level refusal, e.g. order not pending
        return f"Not done: {data['error']}"
    log_event('action_executed', tool=action['tool'])
    return f"Done: {action['summary']}"
