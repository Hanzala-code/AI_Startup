# Push Week 12 to GitHub

Repo: https://github.com/Hanzala-code/AI_Startup (your clone: `C:\Users\Shoaib Ur Rehman\AI_Startup`)

## What goes on GitHub
`README.md`, `app.py`, `product.py`, `agent.py`, `my_product_server.py`, `requirements.txt`, `analysis.py`, `sessions/obs.csv`, `sessions/sus.csv`, `sessions/issues.csv`, `sessions/history.csv`, `session_kit.md`, `presentation3_plan.md`, `lab_forms.md`, `check_your_understanding.md`, `linkedin_post.md`, `FILE_INDEX.md`, `WEEK12.md`, `.gitignore`, `.gitattributes`, `docs/`, and the notebook as `notebooks/week12.ipynb`.

## What stays on your laptop (the `.gitignore` keeps it out)
`session_notes/`, `sessions_plan.md`, `sessions/session_map.csv`, `sessions/brand_profile.csv`, `WRAP_UP_STATUS.md`, `team_workplan.md`, `feedback_log.csv`, `.streamlit/secrets.toml`. These contain brand names, the owners' figures, or keys. Push brand names and loss figures only if that owner agreed. Check `feedback_log.csv` for personal data before you ever commit it.

## Commands (PowerShell)
Unzip `week12_all_files.zip` first; use the path of the unzipped `week12` folder below.
```powershell
cd "C:\Users\Shoaib Ur Rehman\AI_Startup"
git pull
robocopy "C:\Users\Shoaib Ur Rehman\Desktop\week12_unzipped\week12" week12 /E /XD .venv .streamlit __pycache__ /XF feedback_log.csv
mkdir notebooks -ErrorAction SilentlyContinue
Copy-Item week12\Week_12_MVP_User_Testing.ipynb notebooks\week12.ipynb
Remove-Item week12\Week_12_MVP_User_Testing.ipynb
git status
```
Read the `git status` list. **None** of these may appear: `session_notes`, `session_map.csv`, `brand_profile.csv`, `sessions_plan.md`, `feedback_log.csv`, `secrets.toml`. If one appears, do not commit; tell me.
```powershell
git check-ignore -v week12/session_notes/brand_comparison.md
git add week12 notebooks/week12.ipynb
git commit -m "Week 12: README, session kit, analysis notebook, interview findings"
git push
git log -1 --oneline
```
`check-ignore` should print the `.gitignore` rule that hides the file. A `robocopy` exit code of 0 to 7 means success.

If the PDF fix was not pushed earlier, make sure `week12/.gitattributes` exists with the line `*.pdf binary` and that it is committed, before your teammates pull.

## After the sessions
Add `sessions/obs.csv`, `sus.csv`, `issues.csv`, `history.csv` with real numbers, update the README placeholders, then commit again. Each member should push at least one commit.
