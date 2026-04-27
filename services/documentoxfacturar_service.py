from config.connSQL import get_connectionSQL
from models.documentoxfacturar_model import DocumentoxFacturar

# (Este es tu método actual que trae la Entrega)

def get_documentoxfacturar(ejecutivo, mes=None, ano=None):
    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()


        if mes and ano:

            query = """ SELECT Ejecutivo,Mes,Ano,Mensual,Accesorios,LXT,LXTOPE,Birumen,XGT
                    FROM SAP.dbo.DocumentoxFacturar
                    Where ejecutivo = ? 
                    and mes=? and ano= ? 
                    """
        
            cursor.execute(query, (ejecutivo, mes, ano))

        else:

            query = """ SELECT Ejecutivo,Mes,Ano,Mensual,Accesorios,LXT,LXTOPE,Birumen,XGT
                    FROM SAP.dbo.DocumentoxFacturar
                    Where ejecutivo = ? 
                    and mes=month(getdate()) and ano= year(getdate()) 
                    """            
            cursor.execute(query, (ejecutivo))

        rows = cursor.fetchall()
        docsxfact = [DocumentoxFacturar(*row).to_dict() for row in rows]

        cursor.close()
        conn.close()

        return docsxfact if docsxfact else None

    except Exception as e:
        raise Exception(f"Error al obtener Ventas de Ejecutivo: {str(e)}")