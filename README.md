## 🚀 Getting Started

Follow these instructions to get a copy of the project up and running on your local machine.

### Prerequisites

Ensure you have [Git](https://git-scm.com/downloads) installed on your system.

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/nagendra-gangwar/gen-ai-work-shop.git```

2. **Navigate to the project directory**

    ```bash
    cd gen-ai-work-shop

    ```


# Setup Guide - Cross-Platform

This guide works for **Windows, macOS, and Linux**.

## Option 1: Python Script (Recommended - Works Everywhere)

The easiest way that works on all platforms:

```bash
python3 setup.py
```

Or on Windows:
```cmd
python setup.py
```

This script will:
- Detect your operating system
- Create virtual environment
- Install dependencies
- Create .env file template
- Provide platform-specific activation instructions

## Option 2: Platform-Specific Scripts

### macOS / Linux

```bash
chmod +x setup_venv.sh
./setup_venv.sh
```

Or manually:
```bash
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

### Windows

Double-click `setup_venv.bat` or run:
```cmd
setup_venv.bat
```

Or manually in Command Prompt:
```cmd
python -m venv venv
venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Or in PowerShell:
```powershell
python -m venv venv
venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Setting Up API Key

After setup, edit the `.env` file:

**macOS / Linux:**
```bash
nano .env
# or
vim .env
```

**Windows:**
```cmd
notepad .env
```

Change `your-api-key-here` to your actual Gemini API key.

## Activating Virtual Environment

### macOS / Linux
```bash
source venv/bin/activate
```

### Windows (Command Prompt)
```cmd
venv\Scripts\activate.bat
```

### Windows (PowerShell)
```powershell
venv\Scripts\Activate.ps1
```

## Running the FAQ Q&A System

After activating the virtual environment:

```bash
python faq_qa_system.py
```

Or on Windows:
```cmd
python faq_qa_system.py
```

## Troubleshooting

**"python3: command not found" (Linux/Mac)**
- Try: `python setup.py` instead
- Or install Python 3: `sudo apt install python3` (Linux) or `brew install python3` (Mac)

**"python: command not found" (Windows)**
- Make sure Python is installed and added to PATH
- Download from: https://www.python.org/downloads/

**"Permission denied" (Linux/Mac)**
- Make script executable: `chmod +x setup.py`
- Or run: `python3 setup.py` directly

**Virtual environment activation fails**
- Make sure you're in the project directory
- Check that `venv` folder was created
- Try recreating: Delete `venv` folder and run setup again
