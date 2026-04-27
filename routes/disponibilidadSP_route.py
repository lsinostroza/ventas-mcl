from flask import Blueprint, jsonify, request, send_file
from services.disponibilidadSP_service import (
    get_disponibilidad,
    contar_disponibilidad,
    buscar_disponibilidad
)
from utils.exportar_disponibilidad import exportar_herramientas_excel

disponibilidadSP_bp = Blueprint("disponibilidadSP_bp", __name__)

@disponibilidadSP_bp.route("/disponibilidadSP/<string:tipoprod>", methods=["GET"])
def listar_disponibilidad(tipoprod):
    try:
        # 🔹 Parámetros que DataTables envía
        draw = int(request.args.get("draw", 1))
        start = int(request.args.get("start", 0))       # desde qué registro
        length = int(request.args.get("length", 10))    # cuántos registros mostrar
        search_value = request.args.get("search[value]", "").strip()

        # Parámetro adicional tuyo
        catprod = request.args.get("categoria")

        # 🔹 Total de registros sin filtros (para recordsTotal)
        total_records = contar_disponibilidad(tipoprod, catprod)

        if search_value:
            # Si hay búsqueda → obtener filtrados
            data, filtered_count = buscar_disponibilidad(
                tipoprod=tipoprod,
                catprod=catprod,
                search=search_value,
                start=start,
                length=length
            )
        else:
            # Sin búsqueda → traer paginados normales
            data, _ = get_disponibilidad(
                tipoprod=tipoprod,
                catprod=catprod,
                start=start,
                length=length
            )
            filtered_count = total_records  # ✅ importante: coincide con el total

        # 🔹 Respuesta en formato DataTables
        return jsonify({
            "draw": draw,
            "recordsTotal": total_records,
            "recordsFiltered": filtered_count,
            "data": data
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500



@disponibilidadSP_bp.route("/disponibilidadSP/exportar/<string:tipoprod>", methods=["GET"])
def exportar_disponibilidad(tipoprod):
    try:
        # 🔹 Parámetros que DataTables envía
        draw = int(request.args.get("draw", 1))
        start = int(request.args.get("start", 0))       # desde qué registro
        length = int(request.args.get("length", 5000))    # cuántos registros mostrar
        search_value = request.args.get("search[value]", "").strip()

        # Parámetro adicional tuyo
        catprod = request.args.get("categoria")

        # 🔹 Total de registros sin filtros (para recordsTotal)
        # total_records = contar_disponibilidad(tipoprod, catprod)

        if search_value:
            # Si hay búsqueda → obtener filtrados
            data, filtered_count = buscar_disponibilidad(
                tipoprod=tipoprod,
                catprod=catprod,
                search=search_value,
                start=start,
                length=length
            )
        else:
            # Sin búsqueda → traer paginados normales
            data, _ = get_disponibilidad(
                tipoprod=tipoprod,
                catprod=catprod,
                start=start,
                length=length
            )

        # filtered_count = total_records  # ✅ importante: coincide con el total

        # 🔹 Respuesta en formato DataTables
        # return jsonify({
        #     "draw": draw,
        #     "recordsTotal": total_records,
        #     "recordsFiltered": filtered_count,
        #     "data": data
        # })
    
        ruta_archivo = exportar_herramientas_excel(data)
        return send_file(ruta_archivo, as_attachment=True)

    except Exception as e:
        return jsonify({"error": str(e)}), 500

