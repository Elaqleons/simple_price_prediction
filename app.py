import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

import joblib
import pandas as pd


ROOT = Path(__file__).resolve().parent
PROJECT = ROOT / "project"
FEATURES = [
    "area_sqft",
    "bedrooms",
    "bathrooms",
    "floors",
    "house_age_years",
    "parking_spaces",
    "distance_to_city_km",
    "condition_rating_1_to_5",
]

model = joblib.load(PROJECT / "house_price_model.pkl")
scaler = joblib.load(PROJECT / "house_price_scaler.pkl")


class InterfaceHandler(BaseHTTPRequestHandler):
    def _send_json(self, status, payload):
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path not in ("/", "/index.html"):
            self.send_error(404)
            return
        body = (ROOT / "index.html").read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        if self.path != "/predict":
            self.send_error(404)
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            data = json.loads(self.rfile.read(length))
            values = {feature: float(data[feature]) for feature in FEATURES}
        except (KeyError, TypeError, ValueError, json.JSONDecodeError):
            self._send_json(400, {"error": "Please provide a valid value for each property detail."})
            return

        if any(value < 0 for value in values.values()):
            self._send_json(400, {"error": "Property details must be zero or greater."})
            return
        if not 1 <= values["condition_rating_1_to_5"] <= 5:
            self._send_json(400, {"error": "Condition rating must be between 1 and 5."})
            return

        features = pd.DataFrame([values], columns=FEATURES)
        scaled_features = scaler.transform(features)
        estimated_price = float(model.predict(scaled_features)[0])
        self._send_json(200, {"estimated_price": estimated_price})


if __name__ == "__main__":
    address = ("127.0.0.1", 5000)
    print(f"House price interface available at http://{address[0]}:{address[1]}")
    HTTPServer(address, InterfaceHandler).serve_forever()
