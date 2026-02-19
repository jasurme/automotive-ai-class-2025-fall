# PyQt5 Setup

PyQt5 is installed and ready to use!

## What's Installed

- **PyQt5** (5.15.11) - Main GUI framework
- **PyQt5-Qt5** (5.15.17) - Qt5 binaries
- **PyQt5-sip** (12.17.1) - Python bindings
- **pyqt5-tools** (5.15.9.3.3) - Python tools
- **pyqt5-plugins** (5.15.9.2.3) - Qt plugins
- **Qt5** (5.15.17) - Installed via Homebrew (includes Designer)

## Quick Test

Run the example file to verify everything works:

```bash
python qt5/example.py
```

## Common Imports

```python
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QPushButton, QLabel
from PyQt5.QtCore import Qt, QTimer, pyqtSignal
from PyQt5.QtGui import QPixmap, QImage
```

## Qt Designer (Installed!)

Qt Designer is installed and ready to use!

**Launch Qt Designer:**
```bash
# Option 1: Use the helper script
./qt5/open_designer.sh

# Option 2: Direct command
open /opt/homebrew/Cellar/qt@5/5.15.17/libexec/Designer.app
```

**Convert .ui files to Python:**
```bash
pyuic5 -x your_ui_file.ui -o output.py
```

**Workflow:**
1. Design your UI in Qt Designer (save as `.ui` file)
2. Convert `.ui` to Python: `pyuic5 -x design.ui -o ui_design.py`
3. Import and use in your PyQt5 application

## Resources

- [PyQt5 Documentation](https://www.riverbankcomputing.com/static/Docs/PyQt5/)
- [Qt5 Documentation](https://doc.qt.io/qt-5/)

