import os
from flask import Flask, jsonify

app = Flask(__name__)

DOCUMENTOS = [
    {"id": 1, "nombre": "Manual de procedimientos administrativos", "categoria": "Procedimientos", "formato": "PDF"},
    {"id": 2, "nombre": "Política de gestión documental", "categoria": "Normativas", "formato": "PDF"},
    {"id": 3, "nombre": "Formulario de solicitud interna", "categoria": "Formularios", "formato": "DOCX"},
    {"id": 4, "nombre": "Instructivo de archivo y respaldo", "categoria": "Instructivos", "formato": "PDF"},
    {"id": 5, "nombre": "Registro de control de versiones", "categoria": "Registros", "formato": "XLSX"}
]

@app.get("/health")
def health():
    return jsonify({"status": "ok", "servicio": "api-documentos"}), 200

@app.get("/api/documentos")
def listar_documentos():
    categoria = (os.getenv("CATEGORIA_FILTRO") or "").strip().lower()
    documentos = DOCUMENTOS
    if categoria:
        documentos = [d for d in DOCUMENTOS if d["categoria"].lower() == categoria]
    return jsonify({
        "titulo": os.getenv("CATALOGO_TITULO", "Catálogo documental institucional"),
        "total": len(documentos),
        "documentos": documentos
    }), 200

if __name__ == "__main__":
    port = int(os.getenv("API_PORT", "5000"))
    app.run(host="0.0.0.0", port=port)
