# Week 12 file index

## Run the app (frozen version)
| File | What it is |
|------|------------|
| `app.py` | Streamlit page: answers with sources, Confirm and Cancel, thumbs rating, masked log |
| `product.py` | Connects the app to the agent; keeps one MCP connection open |
| `agent.py` | Week 11 agent loop as a module (keys, sources, language rules) |
| `my_product_server.py` | Week 11 MCP server (search, order check, order status, send verification message) |
| `requirements.txt` | Packages to install |
| `.streamlit/secrets.toml.example` | Example for the API key file (never commit the real one) |

## Notebook and analysis
| File | What it is |
|------|------------|
| `Week_12_MVP_User_Testing.ipynb` | Kaggle notebook: writes the app files, tests them, gate test, agent check, and the analysis cells for your session data |
| `analysis.py` | The same analysis as a script, reading `sessions/*.csv` |
| `sessions/obs.csv`, `sus.csv`, `issues.csv` | Empty templates for real session results |
| `sessions/history.csv` | Weeks 9 to 11 results filled in; add Week 12 |
| `sessions/session_map.csv` | Brands, roles and consent columns |
| `sessions/brand_profile.csv` | What each owner reported (to confirm) |

## Sessions
| File | What it is |
|------|------------|
| `session_kit.md` | Consent script (English, Roman Urdu), tasks, session sheet, SUS statements, debrief |
| `sessions_plan.md` | The five users, who facilitates and takes notes |
| `session_notes/U1_..` to `U5_..` `_background.md` | What each owner reported, with readings to confirm |
| `session_notes/U2_..` to `U5_..` `_plan.md` | Brand-specific session plans |
| `session_notes/brand_comparison.md` | The five brands side by side, patterns and limits |
| `session_notes/draft_verification_message.md` | Draft WhatsApp message to show owners |
| `team_workplan.md` | Roles, schedule, messages, practice run |
| `WRAP_UP_STATUS.md` | What is done and what still needs real data |

## Writing and presenting
| File | What it is |
|------|------------|
| `README_week12_section.md` | The README section to paste and fill |
| `presentation3_plan.md` | Slide plan, speakers, demo script, Q and A |
| `check_your_understanding.md` | Model answers and member sections |
| `lab_forms.md` | Cross-team form, peer evaluation, retrospective, Project 4 |
| `GIT_COMMIT_GUIDE.md` | Folder layout and git commands |
| `WEEK12.md` | The first full guide |
