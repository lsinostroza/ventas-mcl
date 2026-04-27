class Clientes:
    def __init__(self, CardCode,Nombre,CardType,RUT,CardName,CodVendedor,Ejecutivo,CreditoMakita,CreditoAseg,Cobrador ):
            
            self.CardCode = CardCode
            self.Nombre = Nombre
            self.CardType = CardType
            self.RUT = RUT
            self.CardName = CardName
            self.CodVendedor = CodVendedor
            self.Ejecutivo = Ejecutivo
            self.CreditoMakita = CreditoMakita
            self.CreditoAseg = CreditoAseg
            self.Cobrador = Cobrador

    def to_dict(self):
        return {

            "CardCode" : self.CardCode,
            "Nombre" : self.Nombre,
            "CardType" : self.CardType,
            "RUT" : self.RUT,
            "CardName" : self.CardName,
            "CodVendedor" : self.CodVendedor,
            "Ejecutivo" : self.Ejecutivo,
            "CreditoMakita" : self.CreditoMakita,
            "CreditoAseg" : self.CreditoAseg,
            "Cobrador" : self.Cobrador

        }


