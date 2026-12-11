# Job Application Tracker — built by 2 AI agents with Concord MCP

Two different AI coding agents built this app in parallel, coordinated by Concord MCP (https://github.com/get-concord-ai/concord-mcp).

- Antigravity built the FastAPI backend (task BACKEND-1)
- Gemini CLI built the HTML/JS frontend (task FRONTEND-1)
- Gemini read Antigravity's handoff to learn the API. Zero file conflicts.

## Concord dashboard
![Dashboard](dashboard.png)

## App
![App](APP.png)

## Run it
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
Then open frontend/index.html in a browser.

## Feedback on Concord
- Liked: tasks, claims and handoffs were clear in the live dashboard
- Gemini CLI's Google login is deprecated, so I used an API key
- PowerShell blocked concord.ps1, so agents used concord.cmd
- A CLI-based agent needed `concord inbox register` before starting work
- One agent marked its task "complete", the other "closed" — would help to clarify the difference

Built by Ragini Gond