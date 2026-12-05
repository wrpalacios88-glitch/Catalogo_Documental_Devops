import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from app import app

class ApiDocumentosTest(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_health_responde_ok(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["status"], "ok")

    def test_endpoint_documentos_entrega_catalogo(self):
        response = self.client.get("/api/documentos")
        data = response.get_json()
        self.assertEqual(response.status_code, 200)
        self.assertGreaterEqual(data["total"], 1)
        self.assertIn("documentos", data)
        self.assertIn("categoria", data["documentos"][0])

if __name__ == "__main__":
    unittest.main(verbosity=2)
