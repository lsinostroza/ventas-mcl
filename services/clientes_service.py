from config.conn import get_connection
from models.clientes_model import Clientes
from utils.logger import configurar_logger

def get_clientes(ejecutivo):

    ejecutivo_val = ""
    logger = configurar_logger()
    
    ejecutivo_val = ejecutivo.upper()
    
    ejecutivos_lista = ["CHERRERA","DMILIANI","CGAJARDO","IMIRANDA","RAGUILERA","MMOLINA","CFUENTES","SMARTINEZ","ILOPEZ","JPALMA","CAGUIRRE"]


    try:
        conn = get_connection()
        cursor = conn.cursor()

        if ejecutivo_val in ejecutivos_lista:

            query = """ 
                SELECT T0."CardCode"
                , CASE WHEN ifnull(T0."CardFName",'')='' THEN T0."CardName" else CAST(T0."CardFName" AS VARCHAR) END AS "Nombre"
                , T0."CardType", T0."LicTradNum" AS "RUT"
                , CAST(T0."CardName" AS VARCHAR) AS "CardName", T0."SlpCode" AS "CodVendedor"
                , CASE WHEN T0."SlpCode"='-1' THEN 'MAKITA CHILE' ELSE T1."SlpName" END AS "Ejecutivo" 
                , T0."U_CreditoMakita", T0."U_CreditoAseg", T0."U_Cobrador"
                FROM "CLPRDMAKITA"."OCRD" T0 
                LEFT JOIN "CLPRDMAKITA"."OSLP" T1 ON T1."SlpCode"=T0."SlpCode" 
                WHERE T0."CardType"='C' and substring(T0."CardCode", 1, 1) = 'C' 
                AND T1."SlpName" = ? 
                ORDER BY 2 ASC 
            """

            cursor.execute(query, (ejecutivo_val))
            logger.info(f"Filtro EJECUTIVO aplicado para: {ejecutivo}")

        else:

            query = """ 
                SELECT T0."CardCode"
                , CASE WHEN ifnull(T0."CardFName",'')='' THEN T0."CardName" else CAST(T0."CardFName" AS VARCHAR) END AS "Nombre"
                , T0."CardType", T0."LicTradNum" AS "RUT"
                , CAST(T0."CardName" AS VARCHAR) AS "CardName", T0."SlpCode" AS "CodVendedor"
                , CASE WHEN T0."SlpCode"='-1' THEN 'MAKITA CHILE' ELSE T1."SlpName" END AS "Ejecutivo" 
                , T0."U_CreditoMakita", T0."U_CreditoAseg", T0."U_Cobrador"
                FROM "CLPRDMAKITA"."OCRD" T0 
                LEFT JOIN "CLPRDMAKITA"."OSLP" T1 ON T1."SlpCode"=T0."SlpCode" 
                WHERE T0."CardType"='C'  and substring(T0."CardCode", 1, 1) = 'C' 
                ORDER BY 2  ASC
            """

            cursor.execute(query)
            logger.info(f"Filtro SIN EJECUTIVO aplicado")


        rows = cursor.fetchall()
        clientes = [Clientes(*row).to_dict() for row in rows]

        cursor.close()
        conn.close()

        return clientes if clientes else None
    

    except Exception as e:
        logger.error(f"Error en get_clientes: {str(e)}")
        raise Exception(f"Error al obtener Clientes: {str(e)}")