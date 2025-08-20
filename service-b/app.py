import os
import requests
from flask import Flask, jsonify

app = Flask(__name__)

SERVICE_NAME = os.getenv("SERVICE_NAME", "service-b")
APP_PORT = int(os.getenv("APP_PORT", "8081"))
DAPR_HTTP_PORT = int(os.getenv("DAPR_HTTP_PORT", "3500"))
TARGET_APP_ID = os.getenv("TARGET_APP_ID", "service-a")


def build_response(api_name: str):
	return jsonify({
		"service": SERVICE_NAME,
		"api": api_name,
		"message": "ok"
	})


@app.get("/healthz")
def healthz():
	return jsonify({"status": "ok", "service": SERVICE_NAME})


@app.get("/api1")
def api1():
	return build_response("api1")


@app.get("/api2")
def api2():
	return build_response("api2")


@app.get("/api3")
def api3():
	return build_response("api3")


@app.get("/api4")
def api4():
	return build_response("api4")


@app.get("/api5")
def api5():
	return build_response("api5")


@app.get("/trigger-a")
def trigger_a():
	endpoints = ["api1", "api2", "api3", "api4", "api5"]
	results = []
	for ep in endpoints:
		url = f"http://127.0.0.1:{DAPR_HTTP_PORT}/v1.0/invoke/{TARGET_APP_ID}/method/{ep}"
		try:
			resp = requests.get(url, timeout=5)
			content_type = resp.headers.get("content-type", "")
			body = resp.json() if "application/json" in content_type else resp.text
			results.append({"endpoint": ep, "status": resp.status_code, "body": body})
		except Exception as ex:
			results.append({"endpoint": ep, "error": str(ex)})
	return jsonify({
		"caller": SERVICE_NAME,
		"target": TARGET_APP_ID,
		"invoked": len(results),
		"results": results
	})


if __name__ == "__main__":
	app.run(host="0.0.0.0", port=APP_PORT) 