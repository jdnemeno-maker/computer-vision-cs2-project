# computer-vision-cs2-project
College project for computer vision.

## Set up
Run these commands from the project root.
This will be for setting up a virtual environment.

```powershell
python -m venv .venv
```

### Linux and macOS
Activate virtual environment
```bash
source .venv/bin/activate
```

### Windows
Activate virtual environment

```powershell
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, allow it for the current PowerShell session:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

After activation, your terminal prompt should begin with `(.venv)`.

Download required libraries (you should do this each time this updates)
```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Deactivate the virtual environment when finished
```bash
deactivate
```