from config.connSQL import get_connectionSQL
from models.seguimientopedidos_model import SeguimientoPedidos

# (Este es tu método actual que trae la Entrega)

def get_seguimientopedidos(cardcode, ocompra=None, fechaini=None, fechafin=None):
    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()

        if ocompra:

            query = """ Select Vendedor,OrdenVenta,convert(varchar,Fecha,105) as Fecha,RUT,RazonSocial,CardCode,Nombre
                        ,case when isnull(cast(OrdenCompra as varchar),'')='' then '' else cast(OrdenCompra as varchar) end as OrdenCompra
                        ,NumEntrega,CANCELED,convert(varchar,FechaEntrega,105) as FechaEntrega
                        ,case when isnull(DocumentoEntrega,'')='' then '' else DocumentoEntrega end DocumentoEntrega
                        ,case when isnull(FolioGUIA,'')='' then '' else FolioGUIA end FolioGUIA
                        ,case when isnull(cast(URLGuias as varchar(max)),'')='' then '' else cast(URLGuias as varchar(max)) end as URLGuias
                        ,NumFactura
                        ,case when isnull(DocumentoFACT,'')='' then '' else DocumentoFACT end DocumentoFACT
                        ,case when isnull(FolioFactura,'')='' then '' else FolioFactura end FolioFactura
                        ,case when isnull(cast(URLFacturas as varchar(max)),'')='' then '' else cast(URLFacturas as varchar(max)) end as URLFacturas
                        from SAPHANA.."CLPRDMAKITA"."MCL_vSeguimientoPedidosVenta"
                        Where "CardCode" = ? and cast(OrdenCompra as varchar) like ? 
                        and CANCELED='N' 
                        Order by 2 desc
                    """
                
            cursor.execute(query, (cardcode,f"%{ocompra}%"))

        elif fechaini and fechafin:

            query = """ Select Vendedor,OrdenVenta,convert(varchar,Fecha,105) as Fecha,RUT,RazonSocial,CardCode,Nombre
                        ,case when isnull(cast(OrdenCompra as varchar),'')='' then '' else cast(OrdenCompra as varchar) end as OrdenCompra
                        ,NumEntrega,CANCELED,convert(varchar,FechaEntrega,105) as FechaEntrega
                        ,case when isnull(DocumentoEntrega,'')='' then '' else DocumentoEntrega end DocumentoEntrega
                        ,case when isnull(FolioGUIA,'')='' then '' else FolioGUIA end FolioGUIA
                        ,case when isnull(cast(URLGuias as varchar(max)),'')='' then '' else cast(URLGuias as varchar(max)) end as URLGuias
                        ,NumFactura
                        ,case when isnull(DocumentoFACT,'')='' then '' else DocumentoFACT end DocumentoFACT
                        ,case when isnull(FolioFactura,'')='' then '' else FolioFactura end FolioFactura
                        ,case when isnull(cast(URLFacturas as varchar(max)),'')='' then '' else cast(URLFacturas as varchar(max)) end as URLFacturas
                        from SAPHANA.."CLPRDMAKITA"."MCL_vSeguimientoPedidosVenta"
                        Where "CardCode" = ? and convert(varchar,Fecha,105)>= ? and convert(varchar,Fecha,105)<= ? 
                        and CANCELED='N' 
                        Order by 2 desc
                    """
                
            cursor.execute(query, (cardcode,fechaini,fechafin))

        else:

            query = """ Select Vendedor,OrdenVenta,convert(varchar,Fecha,105) as Fecha,RUT,RazonSocial,CardCode,Nombre
                        ,case when isnull(cast(OrdenCompra as varchar),'')='' then '' else cast(OrdenCompra as varchar) end as OrdenCompra
                        ,NumEntrega,CANCELED,convert(varchar,FechaEntrega,105) as FechaEntrega
                        ,case when isnull(DocumentoEntrega,'')='' then '' else DocumentoEntrega end DocumentoEntrega
                        ,case when isnull(FolioGUIA,'')='' then '' else FolioGUIA end FolioGUIA
                        ,case when isnull(cast(URLGuias as varchar(max)),'')='' then '' else cast(URLGuias as varchar(max)) end as URLGuias
                        ,NumFactura
                        ,case when isnull(DocumentoFACT,'')='' then '' else DocumentoFACT end DocumentoFACT
                        ,case when isnull(FolioFactura,'')='' then '' else FolioFactura end FolioFactura
                        ,case when isnull(cast(URLFacturas as varchar(max)),'')='' then '' else cast(URLFacturas as varchar(max)) end as URLFacturas
                        from SAPHANA.."CLPRDMAKITA"."MCL_vSeguimientoPedidosVenta"
                        Where "CardCode" = ?  and month(Fecha)=month(getdate()) and year(Fecha)=year(getdate()) 
                        and CANCELED='N' 
                        Order by 2 desc
                    """
                
            cursor.execute(query, (cardcode,))


        rows = cursor.fetchall()
        pedidos = [SeguimientoPedidos(*row).to_dict() for row in rows]

        cursor.close()
        conn.close()

        return pedidos if pedidos else None

    except Exception as e:
        raise Exception(f"Error al obtener Ordenes de Compra: {str(e)}")