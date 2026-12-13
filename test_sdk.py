import json
import unittest
from pathlib import Path
from jsonschema import ValidationError
from example import handle
from validate import validate


class Tests(unittest.TestCase):
    def test_manifest(self):
        data = json.loads(Path(__file__).with_name("example.json").read_text(encoding="utf-8-sig"))
        validate(data)
        for key, value in [("entryPoint", "../plugin.exe"), ("apiVersion", 2), ("capabilities", ["pauseDownload"])]:
            with self.assertRaises((ValidationError, ValueError)):
                validate({**data, key: value})

    def test_requests(self):
        request = {"jsonrpc": "2.0", "id": 5, "method": "getLibrary"}
        self.assertEqual(handle(request)["result"]["games"][0]["app_id"], "demo-1")
        self.assertEqual(handle(request)["id"], 5)
        self.assertEqual(handle({**request, "method": "install"})["error"]["code"], -32601)
