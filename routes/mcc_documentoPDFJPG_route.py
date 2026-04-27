from flask import Blueprint, jsonify
from services.mcc_documentoPDFJPG_service import MCCDocumentoService

mcc_documento_bp = Blueprint("mcc_documento_bp", __name__)

@mcc_documento_bp.route("/mcc/documento/<int:folio_documento>", methods=["GET"])
def ver_pdf_por_folio(folio_documento):

    resultado, status_code = MCCDocumentoService.get_documento_by_folio(folio_documento)

    # Si el servicio devuelve un Response (PDF inline), se retorna directo
    if not isinstance(resultado, dict):
        return resultado, status_code

    return jsonify(resultado), status_code
