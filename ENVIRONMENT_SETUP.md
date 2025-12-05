# Environment Setup Guide

This document explains how to set up terminal environment injection for the Nutriflow project.

## Overview

Terminal environment injection allows VS Code to automatically load environment variables when you open a terminal or run scripts. This eliminates the need to manually configure settings for each session.

## Files Created

### 1. `.env.local`
- Local development environment variables
- **DO NOT commit to Git** (already in `.gitignore`)
- Used by VS Code and terminal scripts
- Override values here for your local setup

### 2. `.vscode/settings.json`
- VS Code workspace settings
- Configures Python interpreter path
- Sets up terminal environment loading
- Enables Python linting and formatting

### 3. `.vscode/launch.json`
- Debug configuration for FastAPI backend
- FastAPI launch config with auto-reload
- Test runner configuration
- Both read `.env.local` for environment variables

### 4. `scripts/load-env.ps1` (PowerShell)
- PowerShell script to load `.env.local`
- Use in PowerShell terminal before running commands

### 5. `scripts/load-env.bat` (Windows CMD)
- Batch script for Windows Command Prompt
- Parses `.env.local` and sets environment variables

### 6. `scripts/load-env.sh` (Bash/Unix)
- Bash script for macOS/Linux
- Sources `.env.local` into current shell session

## Usage

### Option 1: VS Code Integrated Terminal (Automatic)

When you open an integrated terminal in VS Code, environment variables are automatically loaded:

```powershell
# Terminal automatically has all .env.local variables set
python -m uvicorn app.main:app --reload
```

**Why it works:** `.vscode/settings.json` points to `.env.local`

### Option 2: PowerShell (Manual)

```powershell
cd backend
# Load environment variables
& ..\scripts\load-env.ps1 -EnvFile ..\.env.local

# Now run Python
python -m uvicorn app.main:app --reload
```

### Option 3: Windows CMD (Manual)

```cmd
cd backend
call ..\scripts\load-env.bat
python -m uvicorn app.main:app --reload
```

### Option 4: Bash/Unix (Manual)

```bash
cd backend
source ../scripts/load-env.sh
python -m uvicorn app.main:app --reload
```

## Debugging Environment Variables

### Check if Variables are Loaded (PowerShell)

```powershell
# In VS Code terminal or PowerShell
$env:DATABASE_URL
$env:SECRET_KEY
$env:DEBUG

# Or show all Nutriflow variables
Get-ChildItem env: | Where-Object {$_.Name -like "*DATABASE*"}
```

### Check if Variables are Loaded (CMD)

```cmd
echo %DATABASE_URL%
echo %SECRET_KEY%
echo %DEBUG%
```

### Check if Variables are Loaded (Bash)

```bash
echo $DATABASE_URL
echo $SECRET_KEY
echo $DEBUG
```

## Launch Configurations

### Run FastAPI with Debugger

Press `F5` in VS Code or click Run → Run Without Debugging

- Loads `.env.local` automatically
- Starts uvicorn with `--reload`
- Listens on http://localhost:8000
- Opens interactive API docs at http://localhost:8000/docs

### Run Tests

1. Open Command Palette: `Ctrl+Shift+P`
2. Select "Debug: Select and Start Debugging"
3. Choose "Backend Tests"

Tests will automatically load `.env.local`

## Configuration Details

### `.vscode/settings.json` Keys

```json
{
  "python.envFile": "${workspaceFolder}/.env.local",
  // ↑ Tells Python extension to load this file
  
  "python.defaultInterpreterPath": "${workspaceFolder}/backend/venv/Scripts/python",
  // ↑ Points to virtual environment Python
  
  "terminal.integrated.cwd": "${workspaceFolder}/backend",
  // ↑ Terminal opens in backend directory
  
  "python.terminal.executeInFileDir": true,
  // ↑ Run Python in the file's directory
  
  "PYTHONDONTWRITEBYTECODE": "1"
  // ↑ Prevent .pyc files cluttering the workspace
}
```

### `.vscode/launch.json` Keys

```json
{
  "envFile": "${workspaceFolder}/.env.local",
  // ↑ Loads environment before running debugger
  
  "console": "integratedTerminal",
  // ↑ Show output in VS Code terminal
  
  "redirectOutput": true
  // ↑ Capture all print() statements
}
```

## Environment Variables Reference

| Variable | Default | Purpose |
|----------|---------|---------|
| `DATABASE_URL` | postgresql://... | PostgreSQL connection string |
| `SECRET_KEY` | dev-secret-key | JWT signing key |
| `ALGORITHM` | HS256 | JWT algorithm |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | 30 | Token expiration time |
| `DEBUG` | True | Debug mode flag |
| `SERVER_HOST` | 0.0.0.0 | Server binding address |
| `SERVER_PORT` | 8000 | Server port |
| `CORS_ORIGINS` | [...] | Allowed CORS origins |
| `API_BASE_URL` | http://localhost:8000 | Frontend API URL |
| `ENVIRONMENT` | development | Environment name |

## Customizing Environment

### For Local Development

Edit `.env.local`:

```dotenv
# Use local PostgreSQL
DATABASE_URL=postgresql://nutriflow_user:nutriflow_pass@localhost:5432/nutriflow_db

# Enable debug mode
DEBUG=True

# Allow localhost and 10.0.2.2 (Android emulator)
CORS_ORIGINS=["http://localhost:3000","http://10.0.2.2:8000"]
```

### For Testing

Create `.env.test`:

```dotenv
DATABASE_URL=postgresql://nutriflow_test:test_pass@localhost:5432/nutriflow_test_db
DEBUG=False
ENVIRONMENT=testing
```

Then in tests:

```python
# tests/conftest.py
from dotenv import load_dotenv
load_dotenv(".env.test")
```

### For Production (DO NOT COMMIT)

Never add production values to version control. Instead:

1. Set environment variables on deployment platform
2. AWS/Heroku/Docker read from platform environment
3. FastAPI reads them automatically via pydantic-settings

## Troubleshooting

### Variables Not Loading in Terminal

**Problem:** `$env:DATABASE_URL` returns empty

**Solution:**
1. Verify `.env.local` exists in project root
2. Check that VS Code terminal is integrated (not external)
3. Reload VS Code: `Ctrl+K, Ctrl+W` to close folder, reopen
4. Try running: `& ..\scripts\load-env.ps1 -EnvFile ..\.env.local`

### "Import Error: No module named 'dotenv'"

**Problem:** Script can't parse `.env.local`

**Solution:**
```bash
pip install python-dotenv
# Already in requirements.txt, but install if needed
```

### Wrong Python Interpreter

**Problem:** Terminal uses wrong Python version

**Solution:**
1. Check setting: `python.defaultInterpreterPath`
2. Verify path exists: `Test-Path "backend/venv/Scripts/python"`
3. Or select interpreter: `Ctrl+Shift+P` → "Python: Select Interpreter"

### CORS Issues in Frontend

**Problem:** Flutter can't reach backend

**Solution:** Update `CORS_ORIGINS` in `.env.local`:
```dotenv
# Add Android emulator IP
CORS_ORIGINS=["http://localhost:8000","http://10.0.2.2:8000"]

# For iOS simulator
CORS_ORIGINS=["http://localhost:8000","http://127.0.0.1:8000"]
```

## Next Steps

1. ✅ Environment injection is now configured
2. ⏭️ Create virtual environment: `python -m venv backend/venv`
3. ⏭️ Install dependencies: `pip install -r backend/requirements.txt`
4. ⏭️ Start FastAPI: Press `F5` in VS Code
5. ⏭️ Test API: Visit http://localhost:8000/docs

## Additional Resources

- [VS Code Python Extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python)
- [pydantic-settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/)
- [Uvicorn Documentation](https://www.uvicorn.org/)
- [FastAPI Environment Variables](https://fastapi.tiangolo.com/advanced/settings/)

---

**Environment injection is ready to use!** 🚀
