from flask import Blueprint, jsonify, request
from services.itemprecio_service import get_itemprecio
from utils.exportar import exportar_entregas_excel

itemprecio_bp = Blueprint("itemprecio_bp", __name__)

@itemprecio_bp.route("/item/<string:item>", methods=["GET"])
def listar_itemprecio(item):
    try:
        # Parámetros opcionales
        catcliente = request.args.get("catcliente")

        # Llamada al servicio con todos los parámetros
        items = get_itemprecio(
            item=item,
            catcliente=catcliente
        )

        if items:
            return jsonify(items)
        else:
            return jsonify({"message": "Item no encontrado"}), 404

    except Exception as e:
        return jsonify({"error": str(e)}), 500


