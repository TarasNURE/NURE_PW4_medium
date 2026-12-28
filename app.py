import json
import math
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from train import predict

BASE = Path(__file__).resolve().parent


def create_server(host="0.0.0.0", port=8000, model_path=BASE / "model.json"):
    model = json.loads(Path(model_path).read_text(encoding="utf-8"))

    class Handler(BaseHTTPRequestHandler):
        def send_json(self, status, value):
            data = json.dumps(value).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            if self.path == "/health":
                self.send_json(200, {"status": "ok", "accuracy": model["accuracy"]})
            else:
                self.send_json(404, {"error": "Not found"})

        def do_POST(self):
            if self.path != "/predict":
                self.send_json(404, {"error": "Not found"})
                return
            try:
                length = int(self.headers.get("Content-Length", "0"))
                if not 0 < length <= 4096:
                    raise ValueError()
                body = json.loads(self.rfile.read(length))
                features = body["features"]
                if not isinstance(features, list) or len(features) != 4:
                    raise ValueError()
                if not all(type(v) in (int, float) and math.isfinite(v) for v in features):
                    raise ValueError()
                self.send_json(200, {"prediction": predict(model, features)})
            except (ValueError, KeyError, TypeError, OverflowError):
                self.send_json(400, {"error": "Provide four finite numeric features"})

    return ThreadingHTTPServer((host, port), Handler)


if __name__ == "__main__":
    print("Iris API running on port 8000", flush=True)
    create_server().serve_forever()
