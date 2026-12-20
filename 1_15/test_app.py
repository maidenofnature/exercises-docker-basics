import http.client
import json
import threading
import unittest
from app import Handler, ThreadingHTTPServer


class TestServer(unittest.TestCase):
    def test_routes(self):
        with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                for path, status, key, value in [
                    ("/", 200, "service", "docker-course"),
                    ("/health", 200, "status", "ok"),
                    ("/bad", 404, "error", "not found"),
                ]:
                    with self.subTest(path=path):
                        conn = http.client.HTTPConnection(*server.server_address, timeout=3)
                        conn.request("GET", path)
                        result = conn.getresponse()
                        self.assertEqual(result.status, status)
                        self.assertEqual(json.load(result)[key], value)
                        conn.close()
            finally:
                server.shutdown()
                thread.join()
