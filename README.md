# Biox Systems — QR Code Generator (Python)

A simple, reliable QR-code generator you can run from the command line or via a desktop GUI.

## Features
- Generate QR codes from any URL or text
- Save crisp PNG files
- Adjustable **box size** and **border (quiet zone)**
- GUI preview and one-click save (Tkinter)

## Quickstart

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt
```

### CLI usage

```bash
python qr_cli.py "https://example.com" -o out/qr_example.png --box 10 --border 4
```

### GUI usage

```bash
python qr_gui.py
```
Type/paste a URL or any text, press **Generate**, then **Save PNG**.

## Notes
- Uses `qrcode` (with Pillow) and `pypng`
- Default error correction level: `ERROR_CORRECT_M` (~15% damage tolerance)
- The quiet zone (border) should be at least 4 modules for scanners to read reliably

## References
- PyPNG: https://pypi.org/project/pypng/
- qrcode: https://pypi.org/project/qrcode/
- Python in VS Code: https://code.visualstudio.com/docs/languages/python

## License
MIT
