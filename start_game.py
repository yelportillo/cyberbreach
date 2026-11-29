from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import threading
import webbrowser


PROJECT = Path(__file__).resolve().parent


class QuietServer(ThreadingHTTPServer):
    allow_reuse_address = True


if __name__ == "__main__":
    import os
    os.chdir(PROJECT)
    server = QuietServer(("127.0.0.1", 0), SimpleHTTPRequestHandler)
    url = f"http://127.0.0.1:{server.server_port}/index.html"
    print(f"Cyber Breach is running at {url}")
    print("Keep this window open while you play. Press Ctrl+C to stop.")
    threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nCyber Breach stopped.")
    finally:
        server.server_close()
