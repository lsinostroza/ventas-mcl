from config.connSQL import get_connectionSQL
from models.disponibilidad_model import DisponibilidadStock

def contar_disponibilidad(tipoprod, catprod=None):
    """Cuenta total de registros sin paginar (para recordsTotal)."""
    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()

        if catprod:
            query = """
                SELECT COUNT(*) 
                FROM SAP.dbo.StockBodegaVentas01
                WHERE TipoProducto = ? AND U_CategoriaProducto = ? 
                AND SUBSTRING(U_TipoItem,1,2)<>'02' AND ItemCode NOT LIKE '%-M' AND ItemCode NOT LIKE '%-C' 
            """
            cursor.execute(query, (tipoprod, catprod))
        else:
            query = """
                SELECT COUNT(*) 
                FROM SAP.dbo.StockBodegaVentas01
                WHERE TipoProducto = ? 
                AND ItemCode NOT LIKE '%-M' AND ItemCode NOT LIKE '%-C' 
            """
            cursor.execute(query, (tipoprod,))

        total = cursor.fetchone()[0]
        cursor.close()
        conn.close()
        return total

    except Exception as e:
        raise Exception(f"Error al contar disponibilidad: {str(e)}")


def get_disponibilidad(tipoprod, catprod=None, start=0, length=10):
    """Obtiene registros paginados usando ROW_NUMBER() (SQL Server 2008)."""
    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()

        base_query = f"""
            WITH DisponibilidadPaginada AS (
                SELECT 
                    ROW_NUMBER() OVER (ORDER BY ItemCode) AS RowNum,
                    TipoProducto, U_TipoItem, U_MasterItem, ItemCode, Descripcion, U_CategoriaProducto,
                    ISNULL(U_Reemplazo,'') AS U_Reemplazo,
                    ISNULL(U_Alternativo1,'') AS U_Alternativo1,
                    ISNULL(U_Alternativo2,'') AS U_Alternativo2,
                    ISNULL(CodeBars,'') AS CodeBars,
                    ISNULL(U_Certificado,'') AS U_Certificado
                    , cast(ENEA as int) as 'ENEA'
                    , cast(ANTOFA as int) as 'ANTOFA'
                    , cast(TEMUCO as int) as 'TEMUCO'
                    , cast(COPIAPO as int) as 'COPIAPO'
                    , cast(Precio as int) as 'Precio'
                    , CASE WHEN (ENEA+ANTOFA+TEMUCO+COPIAPO)>0 THEN 'S' ELSE 'N' END AS Disponibilidad
                FROM SAP.dbo.StockBodegaVentas01
                WHERE TipoProducto = ? 
                AND ItemCode NOT LIKE '%-M' AND ItemCode NOT LIKE '%-C' 
                {"AND U_CategoriaProducto = ?" if catprod else ""}
            )
            SELECT * 
            FROM DisponibilidadPaginada
            WHERE RowNum BETWEEN ? AND ?
            ORDER BY RowNum
        """

        params = [tipoprod]
        if catprod:
            params.append(catprod)

        # DataTables manda start=0, length=10 → necesitamos rango 1 a 10
        desde = start + 1
        hasta = start + length
        params.extend([desde, hasta])

        cursor.execute(base_query, tuple(params))
        rows = cursor.fetchall()

        disponibilidad = [DisponibilidadStock(*row[1:]).to_dict() for row in rows]  
        # row[0] es RowNum, así que hacemos slice [1:]

        cursor.close()
        conn.close()

        total = contar_disponibilidad(tipoprod, catprod)
        return disponibilidad, total

    except Exception as e:
        raise Exception(f"Error al obtener disponibilidad: {str(e)}")


def buscar_disponibilidad(tipoprod, catprod=None, search="", start=0, length=10):
    """Búsqueda con LIKE usando ROW_NUMBER()."""
    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()

        base_query = f"""
            WITH DisponibilidadPaginada AS (
                SELECT 
                    ROW_NUMBER() OVER (ORDER BY ItemCode) AS RowNum,
                    TipoProducto, U_TipoItem, U_MasterItem, ItemCode, Descripcion, U_CategoriaProducto,
                    ISNULL(U_Reemplazo,'') AS U_Reemplazo,
                    ISNULL(U_Alternativo1,'') AS U_Alternativo1,
                    ISNULL(U_Alternativo2,'') AS U_Alternativo2,
                    ISNULL(CodeBars,'') AS CodeBars,
                    ISNULL(U_Certificado,'') AS U_Certificado
                    , cast(ENEA as int) as 'ENEA'
                    , cast(ANTOFA as int) as 'ANTOFA'
                    , cast(TEMUCO as int) as 'TEMUCO'
                    , cast(COPIAPO as int) as 'COPIAPO'
                    , cast(Precio as int) as 'Precio'
                    , CASE WHEN (ENEA+ANTOFA+TEMUCO+COPIAPO)>0 THEN 'S' ELSE 'N' END AS Disponibilidad
                FROM SAP.dbo.StockBodegaVentas01
                WHERE TipoProducto = ?
                  AND (ItemCode LIKE ? OR Descripcion LIKE ?) 
                  AND ItemCode NOT LIKE '%-M' AND ItemCode NOT LIKE '%-C' 
                  {"AND U_CategoriaProducto = ?" if catprod else ""}
            )
            SELECT * 
            FROM DisponibilidadPaginada
            WHERE RowNum BETWEEN ? AND ?
            ORDER BY RowNum
        """

        params = [tipoprod, f"%{search}%", f"%{search}%"]
        if catprod:
            params.append(catprod)

        desde = start + 1
        hasta = start + length
        params.extend([desde, hasta])

        cursor.execute(base_query, tuple(params))
        rows = cursor.fetchall()
        disponibilidad = [DisponibilidadStock(*row[1:]).to_dict() for row in rows]

        # contar filtrados
        count_query = f"""
            SELECT COUNT(*)
            FROM SAP.dbo.StockBodegaVentas01
            WHERE TipoProducto = ?
              AND (ItemCode LIKE ? OR Descripcion LIKE ?) 
              AND ItemCode NOT LIKE '%-M' AND ItemCode NOT LIKE '%-C' 
              {"AND U_CategoriaProducto = ?" if catprod else ""}
        """
        count_params = [tipoprod, f"%{search}%", f"%{search}%"]
        if catprod:
            count_params.append(catprod)

        cursor.execute(count_query, tuple(count_params))
        filtered_count = cursor.fetchone()[0]

        cursor.close()
        conn.close()

        return disponibilidad, filtered_count

    except Exception as e:
        raise Exception(f"Error al buscar disponibilidad: {str(e)}")
