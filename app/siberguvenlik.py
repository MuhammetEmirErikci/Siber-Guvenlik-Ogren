"""Siber Guvenlik Ogren - masaustu uygulamasi.

HTML arayuzu exe'nin icine gomuludur; uygulama arayuzu kendi penceresinde acar.
Ilerleme kaydi cihazda kalir.
"""

import os
import socket
import sys
import threading
import webbrowser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

import webview

APP_TITLE = "Siber Güvenlik Öğren"
APP_FOLDER = "SiberGuvenlikOgren"
HTML_SOURCE = "app.html"  # exe icindeki kopya
HTML_ORIGINAL = "index.html"  # kaynak agacindaki dosya (web/index.html)
PAGE_NAME = "app.html"
PREFERRED_PORT = 8756

# Dis baglantilar (BTK Akademi, video listeleri) varsayilan tarayicida acilir.
EXTERNAL_JS = """
<script>
(function () {
  function openExt(url) {
    try { window.pywebview.api.open_external(url); }
    catch (e) { window.open(url, '_blank'); }
  }
  document.addEventListener('click', function (ev) {
    var a = ev.target && ev.target.closest ? ev.target.closest('a[href]') : null;
    if (!a) return;
    var href = a.getAttribute('href') || '';
    if (/^https?:/i.test(href) || /^mailto:/i.test(href)) {
      ev.preventDefault();
      openExt(a.href);
    }
  }, true);
})();
</script>
"""


def bundle_dir():
    """PyInstaller tek dosya modunda gecici acilan klasor."""
    if getattr(sys, "_MEIPASS", None):
        return sys._MEIPASS
    return os.path.dirname(os.path.abspath(__file__))


def data_dir():
    """Kalici veri klasoru."""
    root = os.environ.get("LOCALAPPDATA") or os.path.expanduser("~")
    path = os.path.join(root, APP_FOLDER)
    os.makedirs(path, exist_ok=True)
    return path


def find_source():
    """HTML'i once gomulu klasorde, sonra kaynak agacinda arar."""
    base = bundle_dir()
    parent = os.path.dirname(base)
    candidates = [
        os.path.join(base, "web", HTML_SOURCE),
        os.path.join(base, "web", HTML_ORIGINAL),
        os.path.join(parent, "web", HTML_ORIGINAL),
        os.path.join(parent, HTML_ORIGINAL),
    ]
    for path in candidates:
        if os.path.isfile(path):
            return path
    raise FileNotFoundError(HTML_ORIGINAL)


def prepare_page():
    """Gomulu HTML'i sabit bir konuma yazar, dis baglanti koprusu ekler."""
    source = find_source()
    target = os.path.join(data_dir(), PAGE_NAME)
    with open(source, encoding="utf-8") as f:
        html = f.read()
    if "</body>" in html:
        html = html.replace("</body>", EXTERNAL_JS + "</body>", 1)
    else:
        html += EXTERNAL_JS
    with open(target, "w", encoding="utf-8") as f:
        f.write(html)
    return target


def free_port(preferred=PREFERRED_PORT):
    """Sabit portu dener; doluysa bos bir port bulur."""
    for port in (preferred, 0):
        try:
            probe = socket.socket()
            probe.bind(("127.0.0.1", port))
            port = probe.getsockname()[1]
            probe.close()
            return port
        except OSError:
            continue
    return 0


def start_server(directory):
    """Yerel sunucu: http kaynagi sayesinde tarayici deposu kalici olur."""
    handler = lambda *a, **kw: SimpleHTTPRequestHandler(  # noqa: E731
        *a, directory=directory, **kw
    )
    port = free_port()
    server = ThreadingHTTPServer(("127.0.0.1", port), handler)
    server.daemon_threads = True
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, port


class Api:
    """Arayuzun Python tarafina ulasan kucuk kopru."""

    def open_external(self, url):
        if isinstance(url, str) and url.lower().startswith(
            ("http://", "https://", "mailto:")
        ):
            webbrowser.open(url)
            return True
        return False

    def app_info(self):
        return {"name": APP_TITLE, "version": "1.0.0"}


def main():
    prepare_page()
    server, port = start_server(data_dir())
    url = "http://127.0.0.1:{}/{}".format(port, PAGE_NAME)
    webview.create_window(
        APP_TITLE,
        url,
        js_api=Api(),
        width=1280,
        height=860,
        min_size=(420, 600),
        background_color="#04070d",
    )
    try:
        webview.start(debug=False)
    finally:
        server.shutdown()


if __name__ == "__main__":
    main()
