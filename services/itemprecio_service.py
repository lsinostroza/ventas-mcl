from config.connSQL import get_connectionSQL
from models.itemprecio_model import ItemPrecio

# (Este es tu método actual que trae productos)

def get_itemprecio(item, catcliente=None):
    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()


        if catcliente=="SERVICIO TECNICO":
            
            query = """
                Select  s.U_tipoItem as 'TipoItem', s.ItemCode as 'Item', s.Descripcion
                , case when isnull(s.U_Reemplazo,'')='' then '' else cast(s.U_reemplazo as varchar) end as 'Reemplazo'
                , case when isnull(s.U_Alternativo1,'')='' then '' else cast(s.U_Alternativo1 as varchar) end as 'Alternativo1'
                , case when isnull(s.U_Alternativo2,'')='' then '' else cast(s.U_alternativo2 as varchar) end as 'Alternativo2'
                , cast(s.Precio as int) as Precio
                , p.EstadoItem
                from SAP.dbo.StockBodegaVentas01 s
                left join SAP.dbo.Productos p on p.ItemCode=s.ItemCode
                where s.TipoProducto in ('Repuestos','Accesorios') and s.ItemCode = ? 
            """
            cursor.execute(query, (item))

        else:

            query = """
                Select  s.U_tipoItem as 'TipoItem', s.ItemCode as 'Item', s.Descripcion
                , case when isnull(s.U_Reemplazo,'')='' then '' else cast(s.U_reemplazo as varchar) end as 'Reemplazo'
                , case when isnull(s.U_Alternativo1,'')='' then '' else cast(s.U_Alternativo1 as varchar) end as 'Alternativo1'
                , case when isnull(s.U_Alternativo2,'')='' then '' else cast(s.U_alternativo2 as varchar) end as 'Alternativo2'
                , cast(s.Precio as int) as Precio
                , p.EstadoItem
                from SAP.dbo.StockBodegaVentas01 s
                left join SAP.dbo.Productos p on p.ItemCode=s.ItemCode
                where s.ItemCode = ? 
            """
            cursor.execute(query, (item))
        
        
        rows = cursor.fetchall()
        itemprecio = [ItemPrecio(*row).to_dict() for row in rows]

        cursor.close()
        conn.close()

        return itemprecio if itemprecio else None

    except Exception as e:
        raise Exception(f"Error al obtener producto: {str(e)}")



