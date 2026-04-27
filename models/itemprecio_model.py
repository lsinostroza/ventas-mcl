class ItemPrecio:
    def __init__(self, TipoItem,Item,Descripcion,Reemplazo,Alternativo1,Alternativo2,Precio,EstadoItem ):
            self.TipoItem = TipoItem
            self.Item = Item
            self.Descripcion = Descripcion
            self.Reemplazo = Reemplazo
            self.Alternativo1 = Alternativo1
            self.Alternativo2 = Alternativo2
            self.Precio = Precio
            self.EstadoItem = EstadoItem

    def to_dict(self):
        return {
             
            "TipoItem" : self.TipoItem,
            "Item" : self.Item,
            "Descripcion" : self.Descripcion,
            "Reemplazo" : self.Reemplazo,
            "Alternativo1" : self.Alternativo1,
            "Alternativo2" : self.Alternativo2,
            "Precio" : self.Precio,
            "EstadoItem" : self.EstadoItem

        }


