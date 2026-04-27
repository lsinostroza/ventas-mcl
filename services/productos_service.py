from config.connSQL import get_connectionSQL
from models.masteritem_model import MasterItem

# (Este es tu método actual que trae laS VENTAS)

def get_productos():
    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()

        query = """
                    Select TipoProducto,TipoItem,ItemCode
                    , case when isnull(MasterItem,'') = '' then '' else MasterItem end 'MasterItem',ItemName
                    , case when isnull(Unidad,'') = '' then '' else Unidad end 'Unidad'
                    , CategoriaProducto,Fabrica,Tecnologia,Costo
                    , case when isnull(Reemplazo,'') = '' then '' else Reemplazo end 'Reemplazo'
                    , case when isnull(Alternativo1,'') = '' then '' else Alternativo1 end 'Alternativo1'
                    , case when isnull(Alternativo2,'') = '' then '' else Alternativo2 end 'Alternativo2'
                    , Voltaje,TipoAccesorio,CategoriaComision,ModeloCargador
                    from SAPHANA.."CLPRDMAKITA"."MCL_vMasterItem" 
                    Order by 1,3 
                """
        cursor.execute(query)
        
        rows = cursor.fetchall()
        productos = [MasterItem(*row).to_dict() for row in rows]

        cursor.close()
        conn.close()

        return productos if productos else None

    except Exception as e:
        raise Exception(f"Error al obtener Productos: {str(e)}")



