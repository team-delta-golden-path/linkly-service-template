from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PAGES = {
    "/": "Your Python service is live. Edit app/main.py to start building.\n",
    "/healthz": "ok\n",
}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        page = PAGES.get(self.path)

        if page is None:
            self.send_error(404)
            return

        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(page.encode())


if __name__ == "__main__":
    print("listening on port 8080")
    ThreadingHTTPServer(("", 8080), Handler).serve_forever()
