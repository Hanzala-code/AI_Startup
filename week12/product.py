"""Adapter between app.py and OUR product (Week 10 RAG + Week 11 agent).

app.py only knows two functions; keep these return formats:
  answer(question, history) -> {'answer': str, 'sources': [str],
                                'pending_action': dict | None}
  execute_action(action)    -> str

The MCP server (my_product_server.py) is started ONCE and kept open on a
background thread, so the embedding model and index load a single time
instead of on every question.

Local run needs the Week 10 documents in ./docs (or set DOCS_DIR) and
LLM_API_KEY set. The poisoned courier_update.txt lives in
/kaggle/working/extra_docs, so it is NOT indexed outside Kaggle.
"""
import asyncio
import json
import os
import sys
import threading
import concurrent.futures as cf

from mcp import Client, StdioServerParameters

import agent

HERE = os.path.dirname(os.path.abspath(__file__))
SERVER = StdioServerParameters(
    command=sys.executable,
    args=[os.path.join(HERE, 'my_product_server.py')],
    env={'DOCS_DIR': os.environ.get('DOCS_DIR', os.path.join(HERE, 'docs'))})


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
    rt = _runtime()
    pending = []

    def confirm(name, args):
        """The agent must NOT run side effects here: record, then refuse."""
        pending.append({'tool': name, 'args': args,
                        'summary': _summary(name, args)})
        return False

    out = rt.call(lambda client: agent.run_agent(
        question, confirm, client, rt.tools, rt.names))
    action = pending[0] if pending else None         # one action at a time
    text = out['answer'] or ''
    if action:     # the agent's own text says "declined"; replace it
        text = f"I can do that: {action['summary']}. Please confirm below."
    return {'answer': text, 'sources': out['sources'],
            'pending_action': action}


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
    return f"Done: {action['summary']}"
