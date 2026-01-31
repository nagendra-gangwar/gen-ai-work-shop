#!/usr/bin/env python3

import os
import sys
import subprocess
import platform
from pathlib import Path

def run_command(cmd, check=True):
    print(f"Running: {' '.join(cmd)}")
    result = subprocess.run(cmd, check=check, capture_output=True, text=True)
    if result.returncode != 0 and check:
        print(f"Error: {result.stderr}")
        sys.exit(1)
    return result

def main():
    print("=" * 70)
    print("Setting up Python virtual environment")
    print("=" * 70)
    print()
    
    python_cmd = "python3" if platform.system() != "Windows" else "python"
    
    print(f"Detected OS: {platform.system()}")
    print(f"Using Python: {python_cmd}")
    print()
    
    venv_dir = Path("venv")
    
    if venv_dir.exists():
        print("Virtual environment already exists.")
        response = input("Do you want to recreate it? (y/N): ").strip().lower()
        if response == 'y':
            import shutil
            shutil.rmtree(venv_dir)
            print("Removed existing virtual environment.\n")
        else:
            print("Using existing virtual environment.\n")
    
    if not venv_dir.exists():
        print("Creating Python virtual environment...")
        run_command([python_cmd, "-m", "venv", "venv"])
        print("✓ Virtual environment created\n")
    
    if platform.system() == "Windows":
        activate_script = venv_dir / "Scripts" / "activate.bat"
        pip_path = venv_dir / "Scripts" / "pip.exe"
        python_path = venv_dir / "Scripts" / "python.exe"
    else:
        activate_script = venv_dir / "bin" / "activate"
        pip_path = venv_dir / "bin" / "pip"
        python_path = venv_dir / "bin" / "python"
    
    print("Upgrading pip...")
    run_command([str(python_path), "-m", "pip", "install", "--upgrade", "pip"])
    print("✓ pip upgraded\n")
    
    print("Installing dependencies...")
    requirements_file = Path("requirements.txt")
    if not requirements_file.exists():
        print("Warning: requirements.txt not found!")
    else:
        run_command([str(pip_path), "install", "-r", str(requirements_file)])
        print("✓ Dependencies installed\n")
    
    env_file = Path(".env")
    if not env_file.exists():
        print("Creating .env file template...")
        with open(env_file, "w") as f:
            f.write("GEMINI_API_KEY=your-api-key-here\n")
        print("✓ .env file created")
        print("  Please edit .env and add your Gemini API key\n")
    else:
        print("✓ .env file already exists\n")
    
    print("=" * 70)
    print("Setup complete!")
    print("=" * 70)
    print()
    
    if platform.system() == "Windows":
        print("To activate the virtual environment, run:")
        print(f"  {activate_script}")
        print()
        print("Or in PowerShell:")
        print(f"  {venv_dir}\\Scripts\\Activate.ps1")
    else:
        print("To activate the virtual environment, run:")
        print(f"  source {activate_script}")
    
    print()
    print("Then run the FAQ Q&A system:")
    print("  python faq_qa_system.py")
    print()

if __name__ == "__main__":
    main()
