from config.connSQL import get_connectionSQL
from models.categoriaproducto_model import CategoriaProducto

# (Este es tu método actual que trae la Entrega)

def get_categoriaproductos(tipoprod, catprod=None):
    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()

        if catprod:
            query = """ Select Distinct TipoProducto, '' as 'U_CategoriaProducto' 
                        from SAP.dbo.StockBodegaVentas01 
                        Where TipoProducto = ? and U_CategoriaProducto = ?
                        Union All 
                        Select Distinct TipoProducto, U_CategoriaProducto 
                        from SAP.dbo.StockBodegaVentas01 
                        Where TipoProducto = ? and U_CategoriaProducto = ? 
                        Order by 1,2  """
            
            cursor.execute(query, (tipoprod, catprod,tipoprod, catprod))


        else:

            query = """ Select Distinct TipoProducto, '' as 'U_CategoriaProducto' 
                        from SAP.dbo.StockBodegaVentas01 
                        Where TipoProducto = ? 
                        Union All 
                        Select Distinct TipoProducto, U_CategoriaProducto 
                        from SAP.dbo.StockBodegaVentas01 
                        Where TipoProducto = ? 
                        Order by 1,2  """
            
            cursor.execute(query, (tipoprod,tipoprod))

        rows = cursor.fetchall()
        categorias = [CategoriaProducto(*row).to_dict() for row in rows]

        cursor.close()
        conn.close()

        return categorias if categorias else None

    except Exception as e:
        raise Exception(f"Error al obtener Categorias: {str(e)}")