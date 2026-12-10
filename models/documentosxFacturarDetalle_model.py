class DocumentosxFacturarDetalle:
    def __init__(self, Ejecutivo,CardCode,Nombre,Neto,Mes,Ano):
        self.Ejecutivo = Ejecutivo
        self.CardCode = CardCode
        self.Nombre = Nombre
        self.Neto = Neto
        self.Mes = Mes
        self.Ano = Ano

    def to_dict(self):
        return {
            "Ejecutivo" : self.Ejecutivo,
            "CardCode" : self.CardCode,
            "Nombre" : self.Nombre,
            "Neto" : self.Neto,
            "Mes" : self.Mes,
            "Ano" : self.Ano
        }