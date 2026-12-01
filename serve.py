#!/usr/bin/env python3
"""本地起一个带 COOP/COEP 响应头的静态服务，让浏览器里的 Android 16 能用多核 CPU。

用法：  python3 serve.py [端口]
然后手机浏览器打开： http://127.0.0.1:8099/
"""
import http.server, socketserver, sys, os

PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8099
ROOT = os.path.dirname(os.path.abspath(__file__))


class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=ROOT, **kw)

    def end_headers(self):
        # 跨源隔离：CPU 多线程 + SharedArrayBuffer 需要这两个响应头
        self.send_header("Cross-Origin-Opener-Policy", "same-origin")
        self.send_header("Cross-Origin-Embedder-Policy", "require-corp")
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def log_message(self, *a):
        pass


if __name__ == "__main__":
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.ThreadingTCPServer(("127.0.0.1", PORT), Handler) as httpd:
        print(f"Android 16 页面已启动: http://127.0.0.1:{PORT}/")
        print("Ctrl+C 停止")
        httpd.serve_forever()
