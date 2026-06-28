from http.server import ThreadingHTTPServer

from config import HOST, PORT
from routes.handler import MallHandler


def run():
    server = ThreadingHTTPServer((HOST, PORT), MallHandler)
    print(f"Mall backend running at http://{HOST}:{PORT}")
    server.serve_forever()


if __name__ == "__main__":
    run()
