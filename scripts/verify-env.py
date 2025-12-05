#!/usr/bin/env python3
"""
Verify that environment injection is properly configured
"""
import os
import sys
from pathlib import Path


def check_env_files():
    """Check if environment files exist"""
    print("\n📁 Environment Files Check")
    print("=" * 50)
    
    checks = {
        ".env.local": Path(".env.local"),
        ".env": Path(".env"),
        ".vscode/settings.json": Path(".vscode/settings.json"),
        ".vscode/launch.json": Path(".vscode/launch.json"),
        "scripts/load-env.ps1": Path("scripts/load-env.ps1"),
    }
    
    for name, path in checks.items():
        status = "✓" if path.exists() else "✗"
        print(f"{status} {name}")
    
    return all(p.exists() for p in checks.values())


def check_environment_variables():
    """Check if environment variables are loaded"""
    print("\n🔐 Environment Variables Check")
    print("=" * 50)
    
    vars_to_check = [
        "DATABASE_URL",
        "SECRET_KEY",
        "ALGORITHM",
        "DEBUG",
        "SERVER_HOST",
        "SERVER_PORT",
        "CORS_ORIGINS",
        "ENVIRONMENT",
        "API_BASE_URL",
    ]
    
    loaded = {}
    for var in vars_to_check:
        value = os.getenv(var)
        if value:
            # Mask sensitive values
            if "SECRET" in var or "DATABASE" in var:
                display_value = value[:20] + "..." if len(value) > 20 else value
            else:
                display_value = value
            print(f"✓ {var} = {display_value}")
            loaded[var] = True
        else:
            print(f"✗ {var} (not set)")
            loaded[var] = False
    
    return loaded


def check_python_environment():
    """Check Python environment setup"""
    print("\n🐍 Python Environment Check")
    print("=" * 50)
    
    print(f"Python: {sys.version}")
    print(f"Executable: {sys.executable}")
    
    try:
        import pydantic_settings
        print("✓ pydantic-settings installed")
    except ImportError:
        print("✗ pydantic-settings NOT installed")
    
    try:
        import fastapi
        print("✓ FastAPI installed")
    except ImportError:
        print("✗ FastAPI NOT installed")
    
    try:
        import sqlalchemy
        print("✓ SQLAlchemy installed")
    except ImportError:
        print("✗ SQLAlchemy NOT installed")


def check_vscode_integration():
    """Check VS Code integration"""
    print("\n⚙️  VS Code Integration Check")
    print("=" * 50)
    
    settings_file = Path(".vscode/settings.json")
    if settings_file.exists():
        import json
        try:
            with open(settings_file) as f:
                settings = json.load(f)
            
            # Check key settings
            if settings.get("python.envFile"):
                print(f"✓ python.envFile = {settings['python.envFile']}")
            else:
                print("✗ python.envFile not configured")
            
            if settings.get("terminal.integrated.cwd"):
                print(f"✓ terminal.integrated.cwd = {settings['terminal.integrated.cwd']}")
            else:
                print("✗ terminal.integrated.cwd not configured")
                
        except json.JSONDecodeError:
            print("✗ Invalid JSON in settings.json")
    else:
        print("✗ .vscode/settings.json not found")


def main():
    """Run all checks"""
    print("\n" + "=" * 50)
    print("🚀 Nutriflow Environment Injection Verification")
    print("=" * 50)
    
    files_ok = check_env_files()
    env_vars = check_environment_variables()
    check_python_environment()
    check_vscode_integration()
    
    print("\n" + "=" * 50)
    print("Summary")
    print("=" * 50)
    
    essential_vars = ["DATABASE_URL", "SECRET_KEY"]
    all_vars_loaded = all(env_vars.get(v) for v in essential_vars)
    
    if files_ok and all_vars_loaded:
        print("\n✓ Environment injection is properly configured!")
        print("\nNext steps:")
        print("1. Open a new terminal in VS Code")
        print("2. Run: python -m uvicorn app.main:app --reload")
        print("3. Visit: http://localhost:8000/docs")
        return 0
    else:
        print("\n⚠️  Some checks failed. Review above and fix issues.")
        print("\nTroubleshooting:")
        print("- Ensure .env.local exists in project root")
        print("- Reload VS Code: Ctrl+K, Ctrl+W")
        print("- Check terminal type (use VS Code integrated terminal)")
        return 1


if __name__ == "__main__":
    sys.exit(main())
