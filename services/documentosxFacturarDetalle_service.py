from config.connSQL import get_connectionSQL
from models.documentosxFacturarDetalle_model import DocumentosxFacturarDetalle

def get_documentosxFacturarDetalle (ejecutivo, mes=None, ano=None):

    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()


        if mes and ano:

            query = """ Select distinct c.Ejecutivo, pf.Idcliente as 'CardCode', pf.Nombre
                    , sum(pf.netoEntrega) as 'Neto', month(pf.fechaentrega) as 'Mes', year(pf.fechaentrega) as 'Ano'
                    From v_PendientexFacturarDetalle pf
                    LEFT JOIN sap.dbo.Clientes c on c.CardCode=pf.IDCliente
                    where month(pf.FechaEntrega) = ? and year(pf.fechaentrega) = ? 
                    and c.ejecutivo = ?
                    Group by pf.Idcliente, pf.Nombre, c.Ejecutivo, month(pf.fechaentrega), year(pf.fechaentrega) 
                    Order by 1, 5 desc
                    """
        
            cursor.execute(query, (mes, ano, ejecutivo))

        else:

            query = """ Select distinct c.Ejecutivo, pf.Idcliente as 'CardCode', pf.Nombre
                    , sum(pf.netoEntrega) as 'Neto', month(pf.fechaentrega) as 'Mes', year(pf.fechaentrega) as 'Ano'
                    From v_PendientexFacturarDetalle pf
                    LEFT JOIN sap.dbo.Clientes c on c.CardCode=pf.IDCliente
                    where month(pf.FechaEntrega)=month(getdate()) and year(pf.fechaentrega)=year(getdate())
                    and c.ejecutivo = ? 
                    Group by pf.Idcliente, pf.Nombre, c.Ejecutivo, month(pf.fechaentrega), year(pf.fechaentrega)
                    order by 1, 5 desc
                    """            
            cursor.execute(query, (ejecutivo))

        rows = cursor.fetchall()
        docsxfactdet = [DocumentosxFacturarDetalle(*row).to_dict() for row in rows]

        cursor.close()
        conn.close()

        return docsxfactdet if docsxfactdet else None

    except Exception as e:
        raise Exception(f"Error al obtener Documentos x Facturar: {str(e)}")
