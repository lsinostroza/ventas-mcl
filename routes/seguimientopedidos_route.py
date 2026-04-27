from flask import Blueprint, jsonify, request
import datetime
from services.seguimientopedidos_service import get_seguimientopedidos
from utils.exportar import exportar_entregas_excel

seguirpedidos_bp = Blueprint("seguirpedidos_bp", __name__)

@seguirpedidos_bp.route("/seguimiento/<string:cardcode>", methods=["GET"])
def listar_pedidos(cardcode):
    
    try:

        ocompra = request.args.get("ocompra")
        fini = request.args.get("fechaini") 
        ffin = request.args.get("fechafin")

        if fini and ffin :
            formatoFecha = "%Y-%m-%d" 
            fechaini = datetime.datetime.strptime(fini, formatoFecha)
            fechafin = datetime.datetime.strptime(ffin, formatoFecha)
        else:
            fechaini = request.args.get("fechaini") 
            fechafin = request.args.get("fechafin")
        

        pedidos = get_seguimientopedidos(
            cardcode = cardcode,
            ocompra = ocompra,
            fechaini = fechaini,
            fechafin = fechafin
        )


        if pedidos:
            return jsonify(pedidos)
        else:
            return jsonify({"message": "Ordenes de Compra no encontradas"}), 404
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

