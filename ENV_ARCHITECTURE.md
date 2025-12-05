# Environment Injection - Architecture Diagram

## Flow Diagram: How Environment Variables Load

### Automatic Loading (VS Code)

```
┌─────────────────────────────────────────────────────────────────┐
│                     VS Code Opens                               │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│  Reads: .vscode/settings.json                                   │
│  Finds: python.envFile = ${workspaceFolder}/.env.local          │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│  Python Extension Loads: .env.local                             │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │ DATABASE_URL=postgresql://...                          │    │
│  │ SECRET_KEY=dev-secret-key                              │    │
│  │ DEBUG=True                                              │    │
│  │ SERVER_PORT=8000                                        │    │
│  │ ...                                                     │    │
│  └─────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│  Terminal Initialized with Environment Variables                │
│  $env:DATABASE_URL ✓                                            │
│  $env:SECRET_KEY ✓                                              │
│  $env:DEBUG ✓                                                   │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│  Run: python -m uvicorn app.main:app --reload                  │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│  backend/app/config.py                                          │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │ class Settings(BaseSettings):                          │    │
│  │     env_file = ".env.local"                            │    │
│  │                                                         │    │
│  │ settings = Settings()  # Reads from env!              │    │
│  │ print(settings.DATABASE_URL)  # ✓ Works!              │    │
│  └─────────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│  FastAPI Connected to Database                                  │
│  ✅ All Features Active                                         │
└─────────────────────────────────────────────────────────────────┘
```

## Priority Hierarchy

```
┌─────────────────────────────────────────┐
│  1. OS Environment Variables (Highest)  │  $ export DATABASE_URL=...
├─────────────────────────────────────────┤
│  2. .env.local (Local Development)      │  DATABASE_URL=postgresql://...
├─────────────────────────────────────────┤
│  3. .env (Shared Template)              │  # DATABASE_URL=...
├─────────────────────────────────────────┤
│  4. Default Values (Lowest)             │  DEBUG: bool = False
└─────────────────────────────────────────┘
```

Example: If `DATABASE_URL` is set in:
- Environment → Use it ✅
- `.env.local` → Use it ✅
- `.env` → Use it ✅
- None → Use default ✅

## File Structure Overview

```
Nutriflow/
├── 00_START_HERE.md                    ← Read this first!
├── QUICK_START.md                      ← 2-minute setup
├── ENVIRONMENT_SETUP.md                ← Complete guide
├── ENV_INJECTION_SUMMARY.md            ← What was created
├── SETUP_CHECKLIST.md                  ← Verify setup
├── ENV_INDEX.md                        ← Documentation index
│
├── .env.local                          ← YOUR CONFIG (not in Git)
│   ├── DATABASE_URL=postgresql://...
│   ├── SECRET_KEY=dev-secret-key
│   └── DEBUG=True
│
├── .gitignore                          ← Prevents .env.local commit
│   └── .env.local/
│
├── .vscode/
│   ├── settings.json                   ← Load .env.local automatically
│   ├── launch.json                     ← Debug config
│   └── tasks.json                      ← Build/run tasks
│
├── scripts/
│   ├── load-env.ps1                    ← PowerShell loader
│   ├── load-env.bat                    ← Windows CMD loader
│   ├── load-env.sh                     ← Bash loader
│   └── verify-env.py                   ← Verification tool
│
└── backend/
    ├── .env                            ← TEMPLATE (in Git)
    │   ├── DATABASE_URL=...            ← Placeholder
    │   └── SECRET_KEY=...              ← Placeholder
    │
    ├── app/
    │   ├── config.py                   ← Reads from .env.local
    │   ├── main.py                     ← FastAPI app
    │   └── ...
    │
    └── requirements.txt
```

## Variable Resolution Process

```
Start: Need DATABASE_URL

  ① Check OS Environment
     $ env | grep DATABASE_URL
     Found? → Use it → END
     
  ② Check .env.local (if exists)
     Test-Path ".env.local"?
     Found? → Read it → Use it → END
     
  ③ Check .env (if exists)
     Test-Path ".env"?
     Found? → Read it → Use it → END
     
  ④ Check Pydantic Default
     Settings.DATABASE_URL: str (required)
     Has default? → Use it
     No default? → Error! ✗

Result: settings.DATABASE_URL = postgresql://...
```

## Debug Flow: F5 in VS Code

```
User presses F5
        │
        ▼
.vscode/launch.json activates
        │
        ├─→ "envFile": ".env.local" (loads env)
        ├─→ "module": "uvicorn" (what to run)
        ├─→ "args": ["app.main:app", "--reload"]
        └─→ "console": "integratedTerminal" (show output)
        │
        ▼
Python Debugger Starts
        │
        ├─→ Environment variables loaded ✓
        ├─→ Breakpoints enabled ✓
        ├─→ app/config.py reads from env ✓
        ├─→ FastAPI initializes ✓
        └─→ Uvicorn starts on port 8000 ✓
        │
        ▼
Browser: http://localhost:8000/docs
        │
        ▼
Interactive API Documentation
        │
        ├─→ Can test endpoints
        ├─→ See request/response
        ├─→ Breakpoints hit in debugger
        └─→ Inspect variables
```

## Task Execution: Ctrl+Shift+B

```
Ctrl+Shift+B (Run Default Task)
        │
        ▼
.vscode/tasks.json activates
        │
        ├─→ "label": "Backend: Run FastAPI (Dev)"
        ├─→ "isDefault": true (this runs)
        ├─→ "cwd": "${workspaceFolder}/backend"
        └─→ Inherits current terminal environment
        │
        ▼
Terminal Executes
        │
        └─→ cd backend
        └─→ python -m uvicorn app.main:app --reload
        │
        ▼
FastAPI Running
        │
        └─→ Environment variables already loaded
        └─→ All features available
        └─→ Press Ctrl+C to stop
```

## Manual Loading: External Terminal

```
User opens external PowerShell/CMD
        │
        ▼
Environment is EMPTY (no .env.local)
        │
        ├─→ $ python -m uvicorn app.main:app --reload
        └─→ ✗ ERROR: No DATABASE_URL!
        │
        ▼
User runs script
        │
        ├─→ PowerShell: & .\scripts\load-env.ps1
        ├─→ CMD:       call scripts\load-env.bat
        └─→ Bash:      source scripts/load-env.sh
        │
        ▼
Script Execution
        │
        ├─→ Parse .env.local line by line
        ├─→ Extract KEY=VALUE pairs
        ├─→ SetEnvironmentVariable for each
        └─→ Print "Environment loaded!"
        │
        ▼
Variables Now Available
        │
        ├─→ $env:DATABASE_URL ✓
        ├─→ $env:SECRET_KEY ✓
        └─→ python -m uvicorn app.main:app --reload ✓
```

## Security Flow

```
Git Repository
        │
        ├─→ .gitignore
        │   └─→ .env.local (PRIVATE)
        │       ├─→ NOT tracked ✓
        │       ├─→ NOT committed ✓
        │       ├─→ NOT pushed ✓
        │       └─→ Safe! ✓
        │
        ├─→ .env (SHARED)
        │   ├─→ In Git ✓
        │   ├─→ Committed ✓
        │   ├─→ Pushed to team ✓
        │   └─→ Contains only placeholders
        │
        └─→ source code
            ├─→ No hardcoded secrets ✓
            └─→ Uses settings from environment ✓

Each Developer's Machine
        │
        ├─→ Clone repo
        ├─→ Create own .env.local
        │   ├─→ Local DB credentials
        │   ├─→ Development API keys
        │   └─→ Personal settings
        ├─→ Never shared ✓
        ├─→ No merge conflicts ✓
        └─→ Everyone has different setup ✓

Production
        │
        ├─→ No .env files!
        ├─→ Platform sets environment variables
        │   ├─→ AWS Lambda: Environment Variables
        │   ├─→ Heroku: Config Vars
        │   ├─→ Docker: ENV in Dockerfile
        │   └─→ Kubernetes: Secrets
        └─→ FastAPI reads automatically ✓
```

## Complete Workflow

```
┌─────────────────────────────────────────────────────────────────┐
│                        Development Day                          │
└─────────────────────────────────────────────────────────────────┘

Morning:
  ▼
Open VS Code
  ▼
Integrated terminal opens (Ctrl+`)
  ▼
.env.local automatically loaded
  ▼
$ python -m uvicorn app.main:app --reload
  ▼
✓ Backend running on http://localhost:8000

▼

During Development:
  ▼
Edit backend/app/models/db_models.py
  ▼
Save file
  ▼
uvicorn auto-reloads (--reload flag)
  ▼
Changes immediate!

▼

Testing:
  ▼
Ctrl+Shift+P → Tasks: Run Task
  ▼
Select: Backend: Run Tests
  ▼
$ python -m pytest (with .env.local loaded)
  ▼
✓ Tests pass

▼

Debugging:
  ▼
Set breakpoint in app/routes/auth.py
  ▼
F5 to debug
  ▼
.env.local loaded automatically
  ▼
Hit breakpoint, inspect variables
  ▼
Perfect debugging experience!

▼

End of Day:
  ▼
Ctrl+C to stop backend
  ▼
git status (shows no .env.local ✓)
  ▼
git commit -m "Updated recipes service"
  ▼
✓ Secrets safe!
```

## VS Code Integration Points

```
.vscode/settings.json
        │
        ├─→ python.envFile
        │   └─→ Tells Python extension where to load from
        │       └─→ .env.local
        │
        ├─→ python.defaultInterpreterPath
        │   └─→ Points to venv Python
        │       └─→ backend/venv/Scripts/python
        │
        ├─→ terminal.integrated.cwd
        │   └─→ Terminal starts in
        │       └─→ backend/ directory
        │
        └─→ python.terminal.env
            └─→ Additional environment variables
                └─→ PYTHONDONTWRITEBYTECODE=1

.vscode/launch.json
        │
        └─→ configurations[]
            ├─→ FastAPI Backend
            │   ├─→ envFile: .env.local (loads env)
            │   ├─→ module: uvicorn (what to run)
            │   ├─→ args: app.main:app (entry point)
            │   └─→ console: integratedTerminal (output location)
            │
            └─→ Backend Tests
                ├─→ envFile: .env.local (loads env)
                ├─→ module: pytest (what to run)
                └─→ console: integratedTerminal (output location)

.vscode/tasks.json
        │
        └─→ tasks[]
            ├─→ Backend: Verify Environment
            ├─→ Backend: Run FastAPI (Dev) ← Default (Ctrl+Shift+B)
            ├─→ Backend: Run Tests
            ├─→ Backend: Install Dependencies
            ├─→ Frontend: Flutter Run
            ├─→ PostgreSQL: Start
            └─→ All: Start Full Stack
```

## Success Indicators

```
✅ Setup Complete When:

1. Terminal shows environment variables
   $ $env:DATABASE_URL
   postgresql://...

2. Verification script passes
   $ python scripts/verify-env.py
   ✓ Environment injection is properly configured!

3. Backend starts without errors
   $ python -m uvicorn app.main:app --reload
   INFO:     Uvicorn running on http://0.0.0.0:8000

4. API docs load
   Open http://localhost:8000/docs
   Shows all endpoints

5. Can register a user
   POST /api/auth/register
   Returns token with user info

6. Frontend can connect
   Login with created user
   Navigation works

🚀 You're ready to develop!
```

---

**This diagram shows the complete architecture of environment injection in Nutriflow.**

For step-by-step setup, see `QUICK_START.md`
For troubleshooting, see `ENVIRONMENT_SETUP.md`
For verification, see `SETUP_CHECKLIST.md`
