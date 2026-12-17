# Deploy the app on Streamlit Community Cloud

Repo: https://github.com/Hanzala-code/AI_Startup | main file: `week12/app.py`

1. Put the new `app.py` in `AI_Startup\week12`, test it locally, commit and push (see the chat steps).
2. Go to https://share.streamlit.io and sign in with GitHub. Switch to the workspace of the repo owner (Hanzala-code) first; the deployer needs push access to the repo.
3. Create app: repository `Hanzala-code/AI_Startup`, branch `main`, main file path `week12/app.py`.
4. Advanced settings: Python **3.12**. Secrets (TOML):
```toml
LLM_API_KEY = "your-first-groq-key"
LLM_API_KEY_2 = "optional-second-key"
LLM_API_KEY_3 = "optional-third-key"
APP_ACCESS_CODE = "a-code-you-give-only-to-the-owners"
ADMIN_CODE = "a-different-code-for-the-team"
```
5. Deploy and wait for the build. First start is slow (the embedding model loads).
6. Test: max COD value (PKR 50,000 + one source line), EMI refusal, Confirm/Cancel on ORD-1002, a Roman Urdu question.
7. Before each session day: open the app once to wake it (apps sleep after 12 hours without traffic). After each day: sidebar > Admin code > Download feedback_log.csv (the file is lost on restart).
8. If the page shows "Oh no" or "gone over its resource limits": Manage app > logs. Fix: remove `sentence-transformers` from `week12/requirements.txt` (the app falls back to keyword search; weaker on Roman Urdu), commit and push.
