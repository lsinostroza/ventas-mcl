from flask import Blueprint, jsonify, request
from services.productos_service import get_productos
from utils.exportar import exportar_entregas_excel

masteritem_bp = Blueprint("masteritem_bp", __name__)

@masteritem_bp.route("/productos", methods=["GET"])
def listar_productos():
    try:

        # Llamada al servicio con todos los parámetros
        productos = get_productos()

        if productos:
            return jsonify(productos)
        else:
            return jsonify({"message": "Productos no encontradas"}), 404

    except Exception as e:
        return jsonify({"error": str(e)}), 500


