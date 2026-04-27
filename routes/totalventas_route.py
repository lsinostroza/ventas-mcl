from flask import Blueprint, jsonify, request
from services.totalventas_service import get_totalventas
from utils.exportar import exportar_entregas_excel

totalventas_bp = Blueprint("totalventas_bp", __name__)

@totalventas_bp.route("/ventastotal/<string:ejecutivo>", methods=["GET"])
def listar_totalventas(ejecutivo):
    try:
        
        # Parámetros opcionales
        mes = request.args.get("mes")
        ano = request.args.get("ano")

        # Llamada al servicio con todos los parámetros
        totalventa = get_totalventas(
            ejecutivo=ejecutivo,
            mes=mes,
            ano=ano
        )
        
        if totalventa:
            return jsonify(totalventa)
        else:
            return jsonify({"message": "Total Ventas no encontradas"}), 404
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500


