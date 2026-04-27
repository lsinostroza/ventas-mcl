class MasterItem:
    def __init__(self, TipoProducto,TipoItem,ItemCode,MasterItem,ItemName,Unidad,CategoriaProducto
                 ,Fabrica,Tecnologia,Costo,Reemplazo,Alternativo1,Alternativo2,Voltaje,TipoAccesorio,CategoriaComision,ModeloCargador ):
            
                self.TipoProducto = TipoProducto
                self.TipoItem = TipoItem
                self.ItemCode = ItemCode
                self.MasterItem = MasterItem
                self.ItemName = ItemName
                self.Unidad = Unidad
                self.CategoriaProducto = CategoriaProducto
                self.Fabrica = Fabrica
                self.Tecnologia = Tecnologia
                self.Costo = Costo
                self.Reemplazo = Reemplazo
                self.Alternativo1 = Alternativo1
                self.Alternativo2 = Alternativo2
                self.Voltaje = Voltaje
                self.TipoAccesorio = TipoAccesorio
                self.CategoriaComision = CategoriaComision
                self.ModeloCargador = ModeloCargador

    def to_dict(self):
        return {
                "TipoProducto" : self.TipoProducto,
                "TipoItem" : self.TipoItem,
                "ItemCode" : self.ItemCode,
                "MasterItem" : self.MasterItem,
                "ItemName" : self.ItemName,
                "Unidad" : self.Unidad,
                "CategoriaProducto" : self.CategoriaProducto,
                "Fabrica" : self.Fabrica,
                "Tecnologia" : self.Tecnologia,
                "Costo" : self.Costo,
                "Reemplazo" : self.Reemplazo,
                "Alternativo1" : self.Alternativo1,
                "Alternativo2" : self.Alternativo2,
                "Voltaje" : self.Voltaje,
                "TipoAccesorio" : self.TipoAccesorio,
                "CategoriaComision" : self.CategoriaComision,
                "ModeloCargador" : self.ModeloCargador

        }


