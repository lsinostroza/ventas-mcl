from flask import Blueprint, jsonify, request
import datetime
from services.dondeEstaMiPedido_service import get_dondeEstaMiPedido
from utils.exportar import exportar_entregas_excel
from utils.logger import configurar_logger


dondestaMiPedido_bp = Blueprint("dondestaMiPedido_bp", __name__)

@dondestaMiPedido_bp.route("/seguimiento-pedidos/<string:cardcode>", methods=["GET"])
def listar_pedidos(cardcode):
    
    logger = configurar_logger()


    try:

        ocompra = request.args.get("ocompra")
        fini = request.args.get("fechaini") 
        ffin = request.args.get("fechafin")


        if fini and ffin:
            # 1. Convertimos el YYYY-MM-DD que recibes a objeto datetime
            dt_ini = datetime.datetime.strptime(fini, "%Y-%m-%d")
            dt_fin = datetime.datetime.strptime(ffin, "%Y-%m-%d")

            # 2. Lo enviamos al servicio como DD-MM-YYYY # el formato  .strftime("%Y-%m-%d")
            fechaini = dt_ini.strftime("%Y-%m-%d")
            fechafin = dt_fin.strftime("%Y-%m-%d")

        else:

            fechaini = request.args.get("fechaini")
            fechafin = request.args.get("fechafin")
        
        logger.info(f"Fecha a Consultar {fechaini} hasta {fechafin} para el CardCode {cardcode} o la OC: {ocompra}" )

        pedidos = get_dondeEstaMiPedido(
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

