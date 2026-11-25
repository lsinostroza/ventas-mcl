class Ventas:
    def __init__(self, Entidad,Nombre,CategoriaCliente,Ejecutivo,Cantidad,Neto,CostoNeto,ACCESORIOS,LXT,LXTOPE,BIRUMEN,XGT,Llaves ):
            
            self.Entidad = Entidad
            self.Nombre = Nombre
            self.CategoriaCliente = CategoriaCliente
            self.Ejecutivo = Ejecutivo
            self.Cantidad = Cantidad
            self.Neto = Neto
            self.CostoNeto = CostoNeto
            self.ACCESORIOS = ACCESORIOS
            self.LXT = LXT
            self.LXTOPE = LXTOPE
            self.BIRUMEN = BIRUMEN
            self.XGT = XGT
            self.Llaves = Llaves

    def to_dict(self):
        return {
            "Entidad" : self.Entidad,
            "Nombre" : self.Nombre,
            "CategoriaCliente" : self.CategoriaCliente,
            "Ejecutivo" : self.Ejecutivo,
            "Cantidad" : self.Cantidad,
            "Neto" : self.Neto,
            "CostoNeto" : self.CostoNeto,
            "ACCESORIOS" : self.ACCESORIOS,
            "LXT" : self.LXT,
            "LXTOPE" : self.LXTOPE,
            "BIRUMEN" : self.BIRUMEN,
            "XGT" : self.XGT,
            "Llaves" : self.Llaves

        }


