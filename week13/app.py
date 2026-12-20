"""Project 3 MVP: chat interface over our RAG + agent (Weeks 10 and 11).

Run:  pip install streamlit && streamlit run app.py
Deploy: push to GitHub, use Streamlit Community Cloud; put LLM_API_KEY in the
app's Secrets (read with st.secrets), never in the code.
"""
import csv
import hmac
import os
import re
import time
import traceback
from datetime import datetime

import streamlit as st

from product import answer, execute_action

LOG = 'feedback_log.csv'
MAX_CHARS = 1000  # validate input before calling the model

st.set_page_config(page_title='COD Order Support', layout='centered')
st.title('COD Order Support')
st.caption('Answers come from our store policy documents. '
           'Actions need your OK.')


def _secret(name):
    try:
        return st.secrets[name]
    except Exception:
        return None


# Optional access code (set APP_ACCESS_CODE in the app's Secrets) so strangers
# cannot use up the API quota. If no code is set, the app is open.
_access = _secret('APP_ACCESS_CODE')
if _access and not st.session_state.get('access_ok'):
    _code = st.text_input('Access code', type='password')
    if _code and hmac.compare_digest(str(_code), str(_access)):
        st.session_state.access_ok = True
        st.rerun()
    elif _code:
        st.error('Wrong access code.')
    st.stop()

# Optional admin download of the session log (set ADMIN_CODE in Secrets). The log
# file on a cloud host is wiped when the app restarts or sleeps: download it often.
_admin = _secret('ADMIN_CODE')
if _admin:
    with st.sidebar:
        _pw = st.text_input('Admin code', type='password', key='admin_pw')
        if _pw and hmac.compare_digest(str(_pw), str(_admin)):
            if os.path.exists('feedback_log.csv'):
                with open('feedback_log.csv', 'rb') as _f:
                    st.download_button('Download feedback_log.csv', _f.read(),
                                       file_name='feedback_log.csv', mime='text/csv')
            else:
                st.caption('No log yet.')

if 'messages' not in st.session_state:
    st.session_state.messages = []   # [{'role', 'content', 'sources'}]
    st.session_state.pending = None  # an action waiting for confirmation

# Mask personal data before it reaches the log (log questions, not identities)
MASKS = [(r'\b\d{5}-\d{7}-\d\b', '[CNIC]'),
         (r'(?:\+92[- ]?|\b0)3\d{2}[- ]?\d{7}\b', '[PHONE]'),
         (r'\b[\w.+-]+@[\w-]+(?:\.[\w-]+)+\b', '[EMAIL]')]


def mask(text):
    for pat, tag in MASKS:
        text = re.sub(pat, tag, text)
    return text


def log_event(kind, question='', reply='', extra=''):
    new = not os.path.exists(LOG)
    with open(LOG, 'a', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        if new:
            w.writerow(['time', 'kind', 'question', 'reply', 'extra'])
        w.writerow([datetime.now().isoformat(timespec='seconds'), kind,
                    mask(question), mask(reply[:300]), extra])


# ---- conversation so far ----
for i, m in enumerate(st.session_state.messages):
    with st.chat_message(m['role']):
        st.write(m['content'])
        if m.get('sources'):
            st.caption('Sources: ' + '; '.join(m['sources']))
        if m['role'] == 'assistant' and not m.get('rated'):
            c1, c2, _ = st.columns([1, 1, 8])
            if c1.button('\U0001F44D', key=f'up{i}'):
                m['rated'] = 'up'
                log_event('rating', m.get('question', ''), m['content'], 'up')
            if c2.button('\U0001F44E', key=f'down{i}'):
                m['rated'] = 'down'
                log_event('rating', m.get('question', ''), m['content'],
                          'down')

# ---- an action waiting for the user's decision ----
if st.session_state.pending:
    act = st.session_state.pending
    st.warning(f"Confirm this action: {act['summary']}")
    c1, c2 = st.columns(2)
    if c1.button('Confirm', type='primary'):
        result = execute_action(act)  # ONLY ever called from this branch
        st.session_state.messages.append({'role': 'assistant',
                                          'content': result})
        log_event('action', '', result, act['tool'])
        st.session_state.pending = None
        st.rerun()
    if c2.button('Cancel'):
        st.session_state.messages.append(
            {'role': 'assistant', 'content': 'Cancelled. Nothing was done.'})
        log_event('action_cancelled', '', '', act['tool'])
        st.session_state.pending = None
        st.rerun()

# ---- new question ----
question = st.chat_input('Ask about COD rules, order status, verification...')
if question and question.strip():
    question = question.strip()[:MAX_CHARS]
    st.session_state.messages.append({'role': 'user', 'content': question})
    t0 = time.perf_counter()
    try:
        with st.spinner('Checking the documents...'):
            out = answer(question, st.session_state.messages)
    except Exception as e:  # never show a stack trace
        traceback.print_exc()  # full details go to the terminal, not to the user
        out = {'answer': 'Sorry, the assistant is unavailable right now. '
                         'Please try again in a minute.',
               'sources': [], 'pending_action': None}
        log_event('error', question, '', type(e).__name__)
    secs = time.perf_counter() - t0
    st.session_state.messages.append({'role': 'assistant',
                                      'content': out['answer'],
                                      'sources': out.get('sources', []),
                                      'question': question})
    st.session_state.pending = out.get('pending_action')
    log_event('answer', question, out['answer'], f'{secs:.2f}s')
    st.rerun()
