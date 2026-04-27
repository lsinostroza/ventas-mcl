from flask import Blueprint, jsonify, request
from services.tablaventamensual_service import get_tablaventamensual

tblventames_bp = Blueprint("tblventames_bp", __name__)

@tblventames_bp.route("/tablaventamensual", methods=["GET"])
def listar_tablaventasmensual():
    try:
        
        # Parámetros opcionales
        mes = request.args.get("mes")
        ano = request.args.get("ano")

        # Llamada al servicio con todos los parámetros
        tblventames = get_tablaventamensual(
            mes=mes,
            ano=ano
        )
        
        if tblventames:
            return jsonify(tblventames)
        else:
            return jsonify({"message": "Total Ventas Mensuales no encontradas"}), 404
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500


