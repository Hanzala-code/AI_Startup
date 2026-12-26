"""Fast tests use a scripted fake model: no key, no network, no cost.
Tests marked @pytest.mark.live use the real model and are skipped without a key."""
import json
import os
import types

import pytest

import agent


def _msg(content=None, tool_calls=None):
    return types.SimpleNamespace(content=content, tool_calls=tool_calls)


def _call(name, args):
    return types.SimpleNamespace(
        id='call_1',
        function=types.SimpleNamespace(name=name, arguments=json.dumps(args)))


def fake_step(messages, tools, retries=5):
    """Behaves like the model: ask for a tool first, then answer."""
    user = next(m['content'] for m in reversed(messages) if m['role'] == 'user')
    if messages[-1]['role'] == 'tool':
        return _msg('The COD maximum is PKR 50,000 (cod_policy.pdf, page 1).'), (120, 20)
    u = user.lower()
    if 'verification message' in u or 'remind me' in u:
        return _msg(None, [_call('send_verification_message',
                                 {'order_id': 'ORD-1002', 'channel': 'whatsapp'})]), (100, 10)
    return _msg(None, [_call('search_documents', {'query': user, 'top_k': 3})]), (100, 10)


@pytest.fixture(autouse=True)
def model(request, monkeypatch):
    if request.node.get_closest_marker('live'):
        if not os.getenv('LLM_API_KEY'):
            pytest.skip('LLM_API_KEY not set')
        return
    monkeypatch.setattr(agent, 'llm_step', fake_step)
