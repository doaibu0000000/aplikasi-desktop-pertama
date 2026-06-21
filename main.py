import os
import sys
import time
import webview
from pathlib import Path  # Solusi mutlak untuk menangani spasi & special characters pada URL


class ToolsAPI:
    def generate_fb_links(self, raw_uids):
        lines = raw_uids.strip().split('\n')
        generated_links = []
        for line in lines:
            uid = line.strip()
            if uid:
                generated_links.append(f"[https://www.facebook.com/](https://www.facebook.com/){uid}")
        return "\n".join(generated_links)


def main():
    api = ToolsAPI()

    # DETEKSI BUNDLE PYINSTALLER (--onefile)
    # sys._MEIPASS adalah folder tempat seluruh aset diekstrak di sistem temporary Windows
    if getattr(sys, 'frozen', False) and hasattr(sys, '_MEIPASS'):
        current_dir = sys._MEIPASS
    else:
        current_dir = os.path.dirname(os.path.abspath(__file__))

    html_path = os.path.join(current_dir, "index.html")

    # MENGATASI ERROR "File Not Found" KARENA SPASI DI WINDOWS:
    # Path().as_uri() otomatis mengubah "C:\Users\User Name\..." menjadi "file:///C:/Users/User%20Name/..."
    html_url = Path(html_path).as_uri()

    window = webview.create_window(
        title="Practical Tools Dashboard",
        url=html_url,
        js_api=api,
        width=1150,
        height=720,
        min_size=(900, 600),
        resizable=True,
        hidden=True,  # Sembunyikan jendela saat inisialisasi awal agar transisi mulus
        background_color='#111315'
    )

    def on_loaded():
        window.show()

    # Daftarkan event 'loaded' ke jendela aplikasi
    window.events.loaded += on_loaded

    # Jalankan webview tanpa callback manual di start()
    webview.start(debug=False)


if __name__ == "__main__":
    main()
