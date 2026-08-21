# Executable Builds Directory (`exe`)

This directory is designated for compiled standalone executable distributions (`.exe` for Windows).

To build an executable using PyInstaller:
```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name "MemoryMatchGame" "App/source code/vedika.py"
```
The output binary will be placed here.
