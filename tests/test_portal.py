
import threading
import unittest
from http.server import HTTPServer
from urllib.request import urlopen

from portal.app import PortalHandler


class PortalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), PortalHandler)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(
            target=cls.server.serve_forever,
            daemon=True,
        )
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.thread.join()
        cls.server.server_close()

    def test_health(self):
        url = f"http://127.0.0.1:{self.port}/health"

        with urlopen(url, timeout=5) as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(response.read(), b"OK")
    def test_portal_banner(self):
        url = f"http://127.0.0.1:{self.port}/"

        with urlopen(url, timeout=5) as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(
                response.read(),
                b"Ministry Administrative Services Portal - DevOps Capstone"
            )
