from flask import Blueprint, jsonify, request
from services.documentosxFacturarDetalle_service import get_documentosxFacturarDetalle
from utils.exportar import exportar_entregas_excel

docsxfacturardet_bp = Blueprint("docsxfacturardet_bp", __name__)

@docsxfacturardet_bp.route("/documentoxfacturardet/<string:ejecutivo>", methods=["GET"])
def listar_docsxfacturar_detalle(ejecutivo):
    try:
        
        # Parámetros opcionales
        mes = request.args.get("mes")
        ano = request.args.get("ano")

        # Llamada al servicio con todos los parámetros
        docsxfacturardet = get_documentosxFacturarDetalle(
            ejecutivo=ejecutivo,
            mes=mes,
            ano=ano
        )
        
        if docsxfacturardet:
            return jsonify(docsxfacturardet)
        else:
            return jsonify({"message": "Documentos x facturar no encontrados"}), 404
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500


