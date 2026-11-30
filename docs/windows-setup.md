# Windows 11 and VS Code setup

Install Python 3.12, Git and VS Code from their official websites. Install the Python and Jupyter VS Code extensions. In PowerShell:

```powershell
git clone https://github.com/AustinDDev/python-refresh.git
cd python-refresh
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e '.[dev]'
code .
```

If activation is blocked, use `.\.venv\Scripts\python.exe` directly rather than weakening system policy. Select `.venv` using Python: Select Interpreter and choose the same notebook kernel. Run `python -m pytest -q` from the root. For daily student tests set `ACADEMY_STUDENT=1` in PowerShell using `$env:ACADEMY_STUDENT='1'`.
