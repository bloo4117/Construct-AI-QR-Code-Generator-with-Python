import argparse
from pathlib import Path
import qrcode

def make_qr(data: str, out: Path, box_size: int = 10, border: int = 4):
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=box_size,
        border=border
    )
    qr.add_data(data.strip())
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out)
    return out

def main():
    p = argparse.ArgumentParser(description="Generate a QR code PNG from a URL or any text.")
    p.add_argument("data", help="URL or text to encode")
    p.add_argument("-o", "--out", default="qr.png", help="Output PNG filename")
    p.add_argument("--box", type=int, default=10, help="Box size in pixels per module")
    p.add_argument("--border", type=int, default=4, help="Quiet zone border width in modules")
    args = p.parse_args()

    out_path = Path(args.out)
    path = make_qr(args.data, out_path, args.box, args.border)
    print(f"QR saved to {path.resolve()}")

if __name__ == "__main__":
    main()
