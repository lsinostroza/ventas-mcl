from flask import Blueprint, jsonify, request
from services.ventas_service import get_ventas
from utils.exportar import exportar_entregas_excel

ventas_bp = Blueprint("ventas_bp", __name__)

@ventas_bp.route("/ventas/<string:ejecutivo>", methods=["GET"])
def listar_ventas(ejecutivo):
    try:
        # Parámetros opcionales
        mes = request.args.get("mes")
        ano = request.args.get("ano")

        # Llamada al servicio con todos los parámetros
        ventas = get_ventas(
            ejecutivo=ejecutivo,
            mes=mes,
            ano=ano
        )

        if ventas:
            return jsonify(ventas)
        else:
            return jsonify({"message": "Ventas no encontradas"}), 404

    except Exception as e:
        return jsonify({"error": str(e)}), 500



# @entrega_bp.route('/entrega/exportar/<string:docnum>', methods=['GET'])
# def exportar_entrega(docnum):
#     try:
#         data = get_entrega(docnum)
#         if not data:
#             return jsonify({"message": "No se encontraron entregas"}), 404

#         ruta_archivo = exportar_entregas_excel(data)
#         return send_file(ruta_archivo, as_attachment=True)

#     except Exception as e:
#         return jsonify({"error": str(e)}), 500
