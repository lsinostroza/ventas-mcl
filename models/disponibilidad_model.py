class DisponibilidadStock:
    def __init__(self, TipoProducto, U_TipoItem, U_MasterItem, ItemCode, Descripcion,
                 U_CategoriaProducto, U_Reemplazo, U_Alternativo1, U_Alternativo2,
                 CodeBars, U_Certificado, ENEA, ANTOFA, TEMUCO, COPIAPO, Precio, Disponibilidad):

            self.TipoProducto = TipoProducto
            self.TipoItem = U_TipoItem
            self.MasterItem = U_MasterItem
            self.ItemCode = ItemCode
            self.Descripcion = Descripcion
            self.CategoriaProducto = U_CategoriaProducto
            self.Reemplazo = U_Reemplazo
            self.Alternativo1 = U_Alternativo1
            self.Alternativo2 = U_Alternativo2
            self.EAN = CodeBars
            self.Certificado = U_Certificado
            self.ENEA = ENEA
            self.ANTOFA = ANTOFA
            self.TEMUCO = TEMUCO
            self.COPIAPO = COPIAPO
            self.Precio = Precio
            self.Disponibilidad = Disponibilidad

    def to_dict(self):
        return {
            "TipoProducto": self.TipoProducto,
            "TipoItem": self.TipoItem,
            "MasterItem": self.MasterItem,
            "ItemCode": self.ItemCode,
            "Descripcion": self.Descripcion,
            "CategoriaProducto": self.CategoriaProducto,
            "Reemplazo": self.Reemplazo,
            "Alternativo1": self.Alternativo1,
            "Alternativo2": self.Alternativo2,
            "EAN": self.EAN,
            "Certificado": self.Certificado,
            "ENEA": self.ENEA,
            "ANTOFA": self.ANTOFA,
            "TEMUCO": self.TEMUCO,
            "COPIAPO": self.COPIAPO,
            "Precio": self.Precio,
            "Disponibilidad": self.Disponibilidad
        }
