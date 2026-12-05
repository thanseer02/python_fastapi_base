# Development Environment

## 1. Python Installation

Install Python 3.11 or newer:

- **macOS:** `brew install python@3.12`
- **Ubuntu/Debian:** `sudo apt update && sudo apt install python3 python3-venv python3-pip`
- **Windows:** Download from [python.org](https://www.python.org/downloads/) and check "Add Python to PATH".

## 2. Virtual Environment Creation

From the project root:

```bash
python3 -m venv .venv
```

## 3. Activation

- **macOS / Linux:**
  ```bash
  source .venv/bin/activate
  ```
- **Windows PowerShell:**
  ```powershell
  .\.venv\Scripts\Activate.ps1
  ```
- **Windows CMD:**
  ```cmd
  .venv\Scripts\activate.bat
  ```

## 4. Interpreter Verification

Confirm the active Python executable is inside `.venv`:

```bash
python -c "import sys; print(sys.executable)"
```

## 5. Dependency Installation

```bash
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

## 6. Troubleshooting

- **PowerShell execution policy error:** Run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`.
- **Command not found (`pytest`, `uvicorn`, `ruff`):** Always invoke via `python -m <tool>` inside the activated `.venv`.
