from config.connSQL import get_connectionSQL
from models.ventas_model import Ventas

# (Este es tu método actual que trae laS VENTAS)

def get_ventas(ejecutivo, mes=None, ano=None):
    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()


        if mes and ano:
            # Consulta por mes y año
            query = """
                SELECT Entidad, Nombre, CategoriaCliente, Ejecutivo,
                       SUM(Cantidad) AS 'Cantidad', SUM(Neto) AS 'Neto', SUM(CostoNeto) AS 'Costoneto',
                       SUM(ACCESORIOS) AS 'ACCESORIOS', SUM(LXT) AS 'LXT', SUM(LXTOPE) AS 'LXTOPE',
                       SUM(BIRUMEN) AS 'BIRUMEN', SUM(XGT) AS 'XGT', sum(Llaves) AS 'Llaves'
                FROM SAP.dbo.v_VentasEjecutivo
                WHERE Ejecutivo = ? 
                and MONTH(Fecha) = ? AND YEAR(Fecha) = ? 
                GROUP BY Entidad, Nombre, CategoriaCliente, Ejecutivo
                ORDER BY Neto DESC
            """
            cursor.execute(query, (ejecutivo, mes, ano))

        else:

            query = """ 
                Select Entidad,Nombre,CategoriaCliente,Ejecutivo
                    ,sum(Cantidad) as 'Cantidad', sum(Neto) as 'Neto', sum(CostoNeto) as 'Costoneto', sum(ACCESORIOS) as 'ACCESORIOS'
                    , sum(LXT) as 'LXT', sum(LXTOPE) as 'LXTOPE', sum(BIRUMEN) as 'BIRUMEN', sum(XGT) as 'XGT', sum(Llaves) as 'Llaves'
                    from SAP.dbo.v_VentasEjecutivo 
                    Where 
                        Fecha>=DATEADD(mm,DATEDIFF(mm,0,cast(GETDATE() as datetime)),0) 
                        and Fecha<=cast(getdate() as datetime) 
                        and Ejecutivo = ? 
					Group By Entidad,Nombre,CategoriaCliente,Ejecutivo
                    Order by Neto Desc 
                """
            cursor.execute(query, (ejecutivo))
        
        
        rows = cursor.fetchall()
        ventas = [Ventas(*row).to_dict() for row in rows]

        cursor.close()
        conn.close()

        return ventas if ventas else None

    except Exception as e:
        raise Exception(f"Error al obtener Ventas de Ejecutivo: {str(e)}")



