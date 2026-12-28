import json
import tempfile
import threading
import unittest
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError

from app import create_server
from train import train, predict


class IrisTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        path = Path(cls.tmp.name) / "model.json"
        cls.model = train(output=path)
        cls.server = create_server("127.0.0.1", 0, path)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()
        cls.tmp.cleanup()

    def test_accuracy(self):
        self.assertGreaterEqual(self.model["accuracy"], 0.9)

    def test_model(self):
        self.assertEqual(predict(self.model, [5.1, 3.5, 1.4, 0.2]), "setosa")

    def test_health(self):
        with urlopen(self.base + "/health", timeout=5) as response:
            self.assertEqual(json.load(response)["status"], "ok")

    def test_prediction(self):
        req = Request(self.base + "/predict", json.dumps(
            {"features": [5.1, 3.5, 1.4, 0.2]}
        ).encode(), {"Content-Type": "application/json"})
        with urlopen(req, timeout=5) as response:
            self.assertEqual(json.load(response)["prediction"], "setosa")

    def test_invalid_input(self):
        req = Request(self.base + "/predict", b'{"features":[1]}',
                      {"Content-Type": "application/json"})
        with self.assertRaises(HTTPError) as error:
            urlopen(req, timeout=5)
        self.assertEqual(error.exception.code, 400)


if __name__ == "__main__":
    unittest.main()
