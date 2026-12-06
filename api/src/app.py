
from flask import Flask, jsonify

app = Flask(__name__)

# Catálogo simulado de documentos administrativos
DOCUMENTOS = [
    {
        "id": 1,
        "nombre": "Manual de procedimientos administrativos",
        "categoria": "Procedimientos",
        "formato": "PDF",
        "estado": "Disponible"
    },
    {
        "id": 2,
        "nombre": "Protocolo de atención y derivación",
        "categoria": "Atención",
        "formato": "PDF",
        "estado": "Disponible"
    },
    {
        "id": 3,
        "nombre": "Formulario de solicitud interna",
        "categoria": "Formularios",
        "formato": "DOCX",
        "estado": "Disponible"
    }
]


# Endpoint para comprobar el estado de la API
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "service": "SaludVida API"
    }), 200


# Endpoint para consultar el catálogo de documentos
@app.route("/api/documentos", methods=["GET"])
def listar_documentos():
    return jsonify({
        "total": len(DOCUMENTOS),
        "documentos": DOCUMENTOS
    }), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
