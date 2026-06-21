import os
import sys
import time
import webview


class ToolsAPI:
    def generate_fb_links(self, raw_uids):
        lines = raw_uids.strip().split('\n')
        generated_links = []
        for line in lines:
            uid = line.strip()
            if uid:
                generated_links.append(f"https://www.facebook.com/{uid}")
        return "\n".join(generated_links)


def main():
    api = ToolsAPI()

    if getattr(sys, 'frozen', False):
        current_dir = os.path.dirname(sys.executable)
    else:
        current_dir = os.path.dirname(os.path.abspath(__file__))

    html_path = os.path.join(current_dir, "index.html")
    html_url = f"file:///{html_path.replace(os.sep, '/')}"

    window = webview.create_window(
        title="Practical Tools Dashboard",
        url=html_url,
        js_api=api,
        width=1150,
        height=720,
        min_size=(900, 600),
        resizable=True,
        hidden=True,  # Sembunyikan jendela saat inisialisasi awal
        background_color='#111315'  # Tetapkan warna dasar gelap
    )

    def show_when_fully_rendered(window_instance):
        # Berikan jeda super singkat (0.1 detik) agar engine browser
        # selesai menggambar/merender struktur CSS dan HTML ke layar di balik memori
        time.sleep(0.5)
        window_instance.show()

    # Picu fungsi penampilan setelah event load file selesai
    webview.start(show_when_fully_rendered, window, debug=False)


if __name__ == "__main__":
    main()