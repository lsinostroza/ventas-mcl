from flask import Blueprint, jsonify, request
from services.documentoxfacturar_service import get_documentoxfacturar
from utils.exportar import exportar_entregas_excel

docsxfacturar_bp = Blueprint("docsxfacturar_bp", __name__)

@docsxfacturar_bp.route("/documentoxfacturar/<string:ejecutivo>", methods=["GET"])
def listar_docsxfacturar(ejecutivo):
    try:
        
        # Parámetros opcionales
        mes = request.args.get("mes")
        ano = request.args.get("ano")

        # Llamada al servicio con todos los parámetros
        docsxfacturar = get_documentoxfacturar(
            ejecutivo=ejecutivo,
            mes=mes,
            ano=ano
        )
        
        if docsxfacturar:
            return jsonify(docsxfacturar)
        else:
            return jsonify({"message": "Documentos x facturar no encontrados"}), 404
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500


