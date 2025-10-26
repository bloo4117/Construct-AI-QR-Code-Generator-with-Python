import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from PIL import Image, ImageTk
import qrcode

APP_TITLE = "Biox Systems – QR Code Generator"

class QRApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry("640x520")
        self.minsize(640, 520)

        frm = ttk.Frame(self, padding=12)
        frm.pack(fill=tk.X)

        ttk.Label(frm, text="URL or text").grid(row=0, column=0, sticky="w", padx=(0,8))
        self.var_text = tk.StringVar()
        self.ent_text = ttk.Entry(frm, textvariable=self.var_text)
        self.ent_text.grid(row=0, column=1, sticky="ew")
        frm.columnconfigure(1, weight=1)

        opts = ttk.Frame(self)
        opts.pack(fill=tk.X, padx=12)
        ttk.Label(opts, text="Box size").grid(row=0, column=0, sticky="w")
        self.var_box = tk.IntVar(value=10)
        ttk.Spinbox(opts, from_=2, to=40, textvariable=self.var_box, width=6).grid(row=0, column=1, padx=(6,18))

        ttk.Label(opts, text="Border").grid(row=0, column=2, sticky="w")
        self.var_border = tk.IntVar(value=4)
        ttk.Spinbox(opts, from_=1, to=20, textvariable=self.var_border, width=6).grid(row=0, column=3, padx=(6,18))

        btns = ttk.Frame(self)
        btns.pack(fill=tk.X, padx=12, pady=(6,6))
        ttk.Button(btns, text="Generate", command=self.generate).pack(side=tk.LEFT)
        ttk.Button(btns, text="Save PNG", command=self.save_png).pack(side=tk.LEFT, padx=(8,0))

        self.preview = ttk.Label(self)
        self.preview.pack(expand=True, fill=tk.BOTH, padx=12, pady=12)

        self.current_img = None
        self.current_tk = None

        # keep preview responsive when resizing
        self.bind("<Configure>", lambda e: self._update_preview())

    def _build_qr(self, text: str, box: int, border: int):
        qr = qrcode.QRCode(
            version=None,
            error_correction=qrcode.constants.ERROR_CORRECT_M,
            box_size=box,
            border=border
        )
        qr.add_data(text.strip())
        qr.make(fit=True)
        return qr.make_image(fill_color="black", back_color="white").convert("RGB")

    def generate(self):
        text = self.var_text.get().strip()
        if not text:
            messagebox.showwarning("Missing input", "Please enter a URL or text to encode")
            return
        try:
            self.current_img = self._build_qr(text, self.var_box.get(), self.var_border.get())
            self._update_preview()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def _update_preview(self):
        if not self.current_img:
            return
        # Fit within preview area
        w = max(self.preview.winfo_width(), 200)
        h = max(self.preview.winfo_height(), 200)
        img = self.current_img.copy()
        img.thumbnail((w-24, h-24))
        self.current_tk = ImageTk.PhotoImage(img)
        self.preview.configure(image=self.current_tk)

    def save_png(self):
        if not self.current_img:
            self.generate()
            if not self.current_img:
                return
        fpath = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG image", "*.png")],
            title="Save QR code"
        )
        if fpath:
            self.current_img.save(fpath)
            messagebox.showinfo("Saved", f"Saved to {fpath}")

if __name__ == "__main__":
    app = QRApp()
    app.mainloop()
