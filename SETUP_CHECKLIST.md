# 🎯 Development Setup Checklist

Use this checklist to verify your environment injection setup is complete and working.

## Pre-Setup Verification

- [ ] VS Code installed (latest version)
- [ ] Python 3.10+ installed (`python --version`)
- [ ] Git installed (`git --version`)
- [ ] PostgreSQL installed and running
- [ ] Flutter installed (for frontend testing)

## Files & Configuration

### Core Files Created
- [ ] `.env.local` exists in project root
- [ ] `.env` exists in backend directory
- [ ] `.gitignore` includes `.env.local`
- [ ] `.vscode/settings.json` created
- [ ] `.vscode/launch.json` created
- [ ] `.vscode/tasks.json` created

### Scripts Created
- [ ] `scripts/load-env.ps1` (PowerShell)
- [ ] `scripts/load-env.bat` (Windows CMD)
- [ ] `scripts/load-env.sh` (Bash/Unix)
- [ ] `scripts/verify-env.py` (Python verification)

### Documentation Created
- [ ] `QUICK_START.md` (2-minute guide)
- [ ] `ENVIRONMENT_SETUP.md` (full reference)
- [ ] `ENV_INJECTION_SUMMARY.md` (this summary)

## Configuration

### .env.local Setup
- [ ] File exists in project root
- [ ] DATABASE_URL points to your PostgreSQL
- [ ] SECRET_KEY is set (even if dev value)
- [ ] DEBUG is True
- [ ] CORS_ORIGINS includes your frontend URL

**Test in PowerShell:**
```powershell
cat .env.local
# Should show:
# DATABASE_URL=postgresql://...
# SECRET_KEY=...
# DEBUG=True
```

### Backend Configuration
- [ ] `backend/app/config.py` updated
- [ ] Config reads from `.env.local`
- [ ] Config falls back to `.env`
- [ ] Settings class has all required fields

**Test in Python:**
```python
import sys
sys.path.insert(0, 'backend')
from app.config import settings
print(f"Database: {settings.DATABASE_URL[:30]}...")
print(f"Environment: {settings.ENVIRONMENT}")
```

## VS Code Settings

### Python Extension
- [ ] Python extension installed
- [ ] Latest version (3.x+)
- [ ] Pylance language server enabled
- [ ] IntelliSense working (autocomplete shows suggestions)

### VS Code Configuration
- [ ] Open `.vscode/settings.json` and verify:
  - [ ] `python.envFile` = `${workspaceFolder}/.env.local`
  - [ ] `python.defaultInterpreterPath` points to venv
  - [ ] `terminal.integrated.cwd` = `${workspaceFolder}/backend`

### Launch Configurations
- [ ] Open `.vscode/launch.json`
- [ ] Two configs visible:
  - [ ] "FastAPI Backend" (F5 to run)
  - [ ] "Backend Tests" (run pytest)

### Tasks Configuration
- [ ] Open `.vscode/tasks.json`
- [ ] Verify tasks include:
  - [ ] Backend: Verify Environment
  - [ ] Backend: Run FastAPI (Dev)
  - [ ] Backend: Run Tests
  - [ ] Backend: Install Dependencies

## Python Environment

### Virtual Environment
- [ ] Virtual environment created: `backend/venv/`
- [ ] Activated in terminal: Shows `(venv)` in prompt
- [ ] Python path is in venv: `which python` shows `/venv/`

### Dependencies Installed
- [ ] Run: `pip list` to verify packages
- [ ] Check for:
  - [ ] FastAPI (0.104.1+)
  - [ ] Uvicorn (0.24.0+)
  - [ ] SQLAlchemy (2.0.23+)
  - [ ] pydantic-settings (2.1.0+)
  - [ ] psycopg2-binary
  - [ ] python-jose
  - [ ] passlib
  - [ ] python-dotenv

## Environment Variable Loading

### Automatic Loading (VS Code Terminal)

```powershell
# Open new terminal in VS Code: Ctrl+`
$env:DATABASE_URL      # Should show your DB URL
$env:DEBUG             # Should show True
$env:SECRET_KEY        # Should show dev key
```

- [ ] DATABASE_URL is set
- [ ] DEBUG is True
- [ ] SECRET_KEY is set
- [ ] SERVER_PORT is set (8000)
- [ ] CORS_ORIGINS is set

### Manual Loading (External Terminal)

```powershell
# PowerShell
& .\scripts\load-env.ps1
$env:DATABASE_URL      # Should now be set

# Windows CMD
call scripts\load-env.bat
echo %DATABASE_URL%    # Should now be set
```

- [ ] PowerShell script loads all variables
- [ ] CMD batch file loads variables
- [ ] Variables persist in session

### Verification Script

```powershell
python scripts/verify-env.py
```

Expected output:
- [ ] ✓ All environment files exist
- [ ] ✓ All required variables are set
- [ ] ✓ Python packages are installed
- [ ] ✓ VS Code integration configured
- [ ] ✓ "Environment injection is properly configured!"

## Database Setup

### PostgreSQL Server
- [ ] PostgreSQL is running
- [ ] Can connect: `psql -U postgres -c "SELECT 1"`
- [ ] Has nutriflow_db database created

### Test Connection
- [ ] Run: `python -c "from sqlalchemy import create_engine; print(create_engine('$env:DATABASE_URL').connect())"`
- [ ] Should show: `<Connection object ...>`

## FastAPI Backend

### Server Startup

**Option A: Debugger (F5)**
- [ ] Press F5 in VS Code
- [ ] Terminal shows "Uvicorn running on http://0.0.0.0:8000"
- [ ] Terminal shows "Loaded AS app"
- [ ] No error messages

**Option B: Manual Command**
```powershell
cd backend
python -m uvicorn app.main:app --reload
```
- [ ] Shows "Uvicorn running"
- [ ] Port 8000 is listening
- [ ] Can interrupt with Ctrl+C

### API Verification
- [ ] Open browser: http://localhost:8000/docs
- [ ] Interactive API documentation loads
- [ ] Shows all endpoints (auth, recipes, planner, etc.)
- [ ] Can expand endpoints and see schemas

## Flutter Frontend

### Setup
- [ ] Flutter installed: `flutter --version`
- [ ] pubspec.yaml exists in frontend/
- [ ] Dependencies resolved: `flutter pub get`
- [ ] No analysis errors: `flutter analyze`

### Test Frontend
- [ ] Start emulator or connect device
- [ ] Run: `flutter run` in frontend directory
- [ ] App starts without errors
- [ ] Can see login screen
- [ ] Can navigate through app

## Full Stack Test

### End-to-End Workflow
1. [ ] Start backend: Press F5 or run uvicorn
2. [ ] Visit API docs: http://localhost:8000/docs
3. [ ] Register a user via API
4. [ ] Start frontend: `flutter run`
5. [ ] Login with created credentials
6. [ ] View home screen
7. [ ] Navigate through tabs

## Security Verification

### Git Ignore
- [ ] Run: `git status`
- [ ] `.env.local` does NOT appear in file list
- [ ] `backend/venv/` does NOT appear in file list
- [ ] `frontend/build/` does NOT appear in file list

### Sensitive Data
- [ ] SECRET_KEY is NOT committed to Git
- [ ] Database passwords are NOT in code
- [ ] All secrets in `.env.local` only
- [ ] `.env.local` is in `.gitignore`

## Optional: Development Tools

### Code Formatting
- [ ] Black installed: `pip install black`
- [ ] Run: `black backend/app/`
- [ ] Code is consistently formatted

### Linting
- [ ] Pylint installed: `pip install pylint`
- [ ] Run: `pylint backend/app/`
- [ ] Review warnings

### Testing
- [ ] Pytest installed: `pip install pytest`
- [ ] Run tests: `pytest backend/tests/`

### Database Migrations
- [ ] Alembic installed: `pip install alembic`
- [ ] Initialize: `alembic init alembic`
- [ ] Create migration: `alembic revision --autogenerate`

## Troubleshooting

### Issue: "Module not found" when running backend

- [ ] Check Python interpreter: `Ctrl+Shift+P` → Select Interpreter
- [ ] Verify venv is used: Path contains `backend/venv`
- [ ] Reinstall packages: `pip install -r requirements.txt`

### Issue: Port 8000 already in use

- [ ] Find process: `netstat -ano | findstr :8000`
- [ ] Kill process: `taskkill /PID <number> /F`
- [ ] Or use different port: `--port 8001`

### Issue: "No PostgreSQL database"

- [ ] Check PostgreSQL running: `psql -U postgres -c "SELECT 1"`
- [ ] Create database: `psql -U postgres -c "CREATE DATABASE nutriflow_db"`
- [ ] Test connection in Python REPL

### Issue: Environment variables not loading

- [ ] Run verification: `python scripts/verify-env.py`
- [ ] Check `.env.local` syntax (no stray quotes)
- [ ] Reload VS Code: `Ctrl+K, Ctrl+W`
- [ ] Try manual load: `. ..\scripts\load-env.ps1`

### Issue: CORS errors in Flutter

- [ ] Update CORS_ORIGINS in `.env.local`
- [ ] For Android emulator: Add `http://10.0.2.2:8000`
- [ ] For iOS simulator: Add `http://127.0.0.1:8000`
- [ ] Restart backend after change

## Final Verification

Run this complete test:

```powershell
# 1. Verify environment
python scripts/verify-env.py

# 2. Start backend
python -m uvicorn app.main:app --reload &

# 3. Test API
curl http://localhost:8000/health

# 4. Check docs
Start-Process http://localhost:8000/docs

# 5. Test database
python -c "from sqlalchemy import create_engine; engine = create_engine(`$env:DATABASE_URL`); print(engine.connect())"

# 6. Start frontend (new terminal)
cd frontend
flutter run
```

All checks pass? **You're ready to develop!** 🚀

---

## Summary

### ✅ Completed
- [x] Environment injection configured
- [x] All files and scripts created
- [x] Documentation provided
- [x] VS Code settings optimized
- [x] Backend ready to run
- [x] Frontend ready to run

### ⏭️ Next Steps
1. Complete this checklist
2. Customize `.env.local` with your database credentials
3. Create PostgreSQL database
4. Run `python scripts/verify-env.py`
5. Press F5 to start backend
6. Test with `flutter run`
7. Start developing! 🎉

---

**Questions?** See [ENVIRONMENT_SETUP.md](./ENVIRONMENT_SETUP.md) for detailed documentation.
