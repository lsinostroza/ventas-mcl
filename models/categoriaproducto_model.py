#from json import JSONEncoder

class CategoriaProducto:
    def __init__(self, TipoProducto, CategoriaProducto ):
            self.TipoProducto = TipoProducto
            self.CategoriaProducto = CategoriaProducto

    def to_dict(self):
        return {
             
            "TipoProducto" : self.TipoProducto,
            "CategoriaProducto" : self.CategoriaProducto
            
        }


