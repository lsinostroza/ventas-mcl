class DocumentoxFacturar:
    def __init__(self, Ejecutivo,Mes,Ano,Mensual,Accesorios,LXT,LXTOPE,Birumen,XGT ):
            
        self.Ejecutivo = Ejecutivo
        self.Mes = Mes
        self.Ano = Ano
        self.Mensual = Mensual
        self.Accesorios = Accesorios
        self.LXT = LXT
        self.LXTOPE = LXTOPE
        self.Birumen = Birumen
        self.XGT = XGT

    def to_dict(self):
        return {
            "Ejecutivo" : self.Ejecutivo,
            "Mes" : self.Mes,
            "Ano" : self.Ano,
            "Mensual" : self.Mensual,
            "Accesorios" : self.Accesorios,
            "LXT" : self.LXT,
            "LXTOPE" : self.LXTOPE,
            "Birumen" : self.Birumen,
            "XGT" : self.XGT

        }


