from flask import Response
from models.mcc_numeroReferencia_model import MCC_NumeroReferencia
from utils.logger import configurar_logger
from config.connSQL import get_connectionSQL

logger = configurar_logger()
conn = get_connectionSQL()


class MCCDocumentoService:

    @staticmethod
    def get_documento_by_folio(folio_documento: int):
        """
        Devuelve automáticamente PDF o JPG según el binario almacenado.
        El usuario solo llama por folio.
        """
        try:
            query = """
                SELECT FolioDocumento
                , case when DocumentoImagen is null then FotoEntrega else DocumentoImagen end as 'ImgDocumento' 
                FROM MCC.dbo.mcc_numerosReferencia
                WHERE FolioDocumento = ?
            """

            cursor = conn.cursor()
            cursor.execute(query, (folio_documento,))
            row = cursor.fetchone()

            if not row:
                return {
                    "ok": False,
                    "error": f"No se encontró registro para FolioDocumento={folio_documento}"
                }, 404

            folio_documento, img_documento = row

            contenido = bytes(img_documento)

            if img_documento and contenido.startswith(b"%PDF"):

                logger.info(
                    f"[MCC_DOCUMENTO] PDF encontrado | Folio={folio_documento} | Size={len(contenido)}"
                )   
                
                return Response(
                    contenido,
                    mimetype="application/pdf",
                    headers={
                        "Content-Disposition": f'inline; filename="folio_{folio_documento}.pdf"',
                        "Content-Length": str(len(contenido)),
                        "Cache-Control": "no-store"
                    }
                ), 200

            elif    img_documento and contenido.startswith(b"\xFF\xD8\xFF") :

                logger.info(
                    f"[MCC_DOCUMENTO] JPG encontrado | Folio={folio_documento} | Size={len(contenido)}"
                )

                return Response(
                    contenido,
                    mimetype="image/jpeg",
                    headers={
                        "Content-Disposition": f'inline; filename="folio_{folio_documento}.jpg"',
                        "Content-Length": str(len(contenido)),
                        "Cache-Control": "no-store"
                    }
                ), 200

            return {
                "ok": False,
                "error": f"El registro con FolioDocumento={folio_documento} no contiene PDF ni JPG"
            }, 404


        except Exception as e:
            logger.error(
                f"[MCC_DOCUMENTO] Error al obtener documento por FolioDocumento={folio_documento}: {str(e)}",
                exc_info=True
            )
            return {
                "ok": False,
                "error": f"Error interno al recuperar el documento: {str(e)}"
            }, 500
        

        