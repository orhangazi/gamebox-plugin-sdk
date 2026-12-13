"""Offline API 1 protocol example. No account, network or filesystem access."""
import json
import sys


def handle(request):
    if not isinstance(request, dict) or request.get("jsonrpc") != "2.0" or "id" not in request:
        return {"jsonrpc": "2.0", "id": None, "error": {"code": -32600, "message": "Invalid request"}}
    response = {"jsonrpc": "2.0", "id": request["id"]}
    method = request.get("method")
    result = {"account": "example", "installed": {}}
    if method == "initialize":
        result["apiVersion"] = 1
    elif method == "getLibrary":
        result["games"] = [{"app_id": "demo-1", "name": "Sample Game"}]
    elif method not in ("getAccount", "getInstalledGames"):
        response["error"] = {"code": -32601, "message": "Unsupported method"}
        return response
    response["result"] = result
    return response


if __name__ == "__main__":
    try:
        message = handle(json.loads(sys.stdin.buffer.readline(65536)))
    except ValueError:
        message = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Parse error"}}
    print(json.dumps(message), flush=True)
