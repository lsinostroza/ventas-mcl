from flask import Blueprint, jsonify, request
from services.clientes_service import get_clientes
from utils.exportar import exportar_entregas_excel

clientes_bp = Blueprint("clientes_bp", __name__)

@clientes_bp.route("/clientes/<string:ejecutivo>", methods=["GET"])

def listar_clientes(ejecutivo):
    try:

        # Llamada al servicio con todos los parámetros
        
        clientes = get_clientes(ejecutivo=ejecutivo)


        if clientes:
            return jsonify(clientes)
        else:
            return jsonify({"message": "Cliente(s) no encontrado(s)"}), 404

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
