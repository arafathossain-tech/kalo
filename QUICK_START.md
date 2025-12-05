# Quick Start Guide

## 🚀 Getting Started with Environment Injection

### What is Environment Injection?

Environment injection automatically loads your `.env.local` file when you open a terminal or run code in VS Code. This means:

- ✅ No more manually setting DATABASE_URL
- ✅ No more forgetting SECRET_KEY
- ✅ Development/test/production configs separated
- ✅ Sensitive data never committed to Git

## 📋 Quick Setup (2 minutes)

### 1. Verify Files Exist

Check that these files were created:

```
Nutriflow/
├── .env.local                    ← Development config
├── .vscode/
│   ├── settings.json             ← VS Code settings
│   └── launch.json               ← Debug configs
├── scripts/
│   ├── load-env.ps1              ← PowerShell loader
│   ├── load-env.bat              ← Windows CMD loader
│   ├── load-env.sh               ← Bash loader
│   └── verify-env.py             ← Verification script
├── backend/
│   ├── app/config.py             ← Updated config
│   └── .env                      ← Shared template
└── ENVIRONMENT_SETUP.md          ← Full documentation
```

### 2. Customize .env.local

Edit `Nutriflow/.env.local` with your local settings:

```dotenv
# Database - modify for your PostgreSQL setup
DATABASE_URL=postgresql://your_username:your_password@localhost:5432/nutriflow_db

# JWT - keep as-is for development
SECRET_KEY=dev-secret-key-not-for-production

# Server
DEBUG=True
SERVER_PORT=8000

# Add Android emulator if testing on Android
CORS_ORIGINS=["http://localhost:3000","http://10.0.2.2:8000"]

# Flutter
API_BASE_URL=http://localhost:8000
```

### 3. Create Virtual Environment

```powershell
# Open PowerShell in Nutriflow/backend
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 4. Verify Configuration

```powershell
# From Nutriflow/ directory
python scripts/verify-env.py
```

Expected output:
```
✓ .env.local
✓ .env
✓ .vscode/settings.json
✓ .vscode/launch.json
✓ scripts/load-env.ps1
✓ DATABASE_URL = postgresql://nutriflow_user:...
✓ SECRET_KEY = dev-secret-key-not-for...
✓ DEBUG = True
✓ Environment injection is properly configured!
```

### 5. Start Backend

```powershell
# Option A: Using VS Code debugger (recommended)
# Press F5 in VS Code to start with full debugging

# Option B: Using terminal
cd backend
python -m uvicorn app.main:app --reload
```

Visit: http://localhost:8000/docs

## 🔧 Different Usage Scenarios

### Scenario 1: Development (VS Code)

**Most common - environment loads automatically**

```
Open VS Code integrated terminal
↓
.env.local automatically loaded
↓
Run: python -m uvicorn app.main:app --reload
```

### Scenario 2: Testing

```
Run with test environment:

python scripts/verify-env.py
pytest tests/
```

### Scenario 3: External Terminal

If using external PowerShell/CMD window:

**PowerShell:**
```powershell
cd backend
& ..\scripts\load-env.ps1
python -m uvicorn app.main:app --reload
```

**Windows CMD:**
```cmd
cd backend
call ..\scripts\load-env.bat
python -m uvicorn app.main:app --reload
```

## 📊 Environment Files Explained

### `.env.local` (Local Development)
- **Visibility:** VS Code only, NOT in Git
- **Purpose:** Your personal development settings
- **Contains:** Local DB credentials, dev API keys
- **Update:** When you change your setup

### `.env` (Shared Template)
- **Visibility:** In Git for team reference
- **Purpose:** Template with all variables
- **Contains:** Placeholder values, comments
- **Update:** When new variables needed

### `ENVIRONMENT_SETUP.md` (Full Guide)
- Complete documentation
- Troubleshooting section
- All configuration options
- Reference for team

## ✅ Verification Checklist

After setup, verify:

- [ ] `.env.local` created in project root
- [ ] `.vscode/settings.json` has `python.envFile` setting
- [ ] `python scripts/verify-env.py` shows all ✓
- [ ] VS Code terminal shows environment variables:
  ```powershell
  $env:DATABASE_URL  # Should output your DB URL
  $env:DEBUG         # Should output True
  ```
- [ ] FastAPI starts: Press F5
- [ ] API docs load: http://localhost:8000/docs

## 🐛 Common Issues

### "DATABASE_URL not found"

**In .env.local, check:**
- Line is not commented (no # at start)
- No quotes: `DATABASE_URL=postgresql://...` ✓
- Not: `DATABASE_URL="postgresql://..."`

### Terminal shows empty variable

**Try:**
```powershell
# Close terminal completely
# Open new VS Code terminal (Ctrl+`)
# Variables should load automatically

# If still empty:
& ..\scripts\load-env.ps1
```

### FastAPI won't start

**Check:**
```powershell
# Is PostgreSQL running?
psql -U postgres -d nutriflow_db -c "SELECT 1"

# Is port 8000 available?
netstat -ano | findstr :8000

# Are all dependencies installed?
pip install -r requirements.txt
```

## 📚 Learn More

- [VS Code Python Settings](https://code.visualstudio.com/docs/python/settings-reference)
- [Pydantic Settings](https://docs.pydantic.dev/latest/concepts/pydantic_settings/)
- [FastAPI Configuration](https://fastapi.tiangolo.com/advanced/settings/)
- [ENVIRONMENT_SETUP.md](./ENVIRONMENT_SETUP.md) - Complete guide

## 🎯 Next Steps

1. ✅ Files created and environment injection enabled
2. ⏭️ Open new VS Code terminal
3. ⏭️ Create PostgreSQL database
4. ⏭️ Run: `python scripts/verify-env.py`
5. ⏭️ Press F5 to start backend
6. ⏭️ Test API at http://localhost:8000/docs
7. ⏭️ Run Flutter frontend: `flutter run`

---

**Environment injection is ready!** 🚀

Questions? See [ENVIRONMENT_SETUP.md](./ENVIRONMENT_SETUP.md) for detailed documentation.
