from flask import Blueprint, jsonify, request
from services.categoriaproducto_service import get_categoriaproductos
from utils.exportar import exportar_entregas_excel

categoriasprod_bp = Blueprint("categoriasprod_bp", __name__)

@categoriasprod_bp.route("/categoriasprod/<string:tipoprod>", methods=["GET"])
def listar_categoriasprod(tipoprod):
    try:

        # Parámetros opcionales
        catprod = request.args.get("catprod")

        # Llamada al servicio con todos los parámetros
        categorias = get_categoriaproductos(
            tipoprod=tipoprod,
            catprod=catprod
        )
        # Llamada al servicio con todos los parámetros
        #categorias = get_categoriaproductos(tipoprod)

        if categorias:
            return jsonify(categorias)
        else:
            return jsonify({"message": "Categorias no encontradas"}), 404
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500


