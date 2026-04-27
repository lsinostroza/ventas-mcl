class SeguimientoPedidos:
    def __init__(self, Vendedor,OrdenVenta,Fecha,RUT,RazonSocial,CardCode,Nombre,OrdenCompra
                 ,NumEntrega,CANCELED,FechaEntrega,DocumentoEntrega,FolioGUIA,URLGuias,NumFactura,DocumentoFACT,FolioFactura,URLFacturas ):
                
                self.Vendedor = Vendedor
                self.OrdenVenta = OrdenVenta
                self.Fecha = Fecha
                self.RUT = RUT
                self.RazonSocial = RazonSocial
                self.CardCode = CardCode
                self.Nombre = Nombre
                self.OrdenCompra = OrdenCompra
                self.NumEntrega = NumEntrega
                self.CANCELED = CANCELED
                self.FechaEntrega = FechaEntrega
                self.DocumentoEntrega = DocumentoEntrega
                self.FolioGUIA = FolioGUIA
                self.URLGuias = URLGuias
                self.NumFactura = NumFactura
                self.DocumentoFACT = DocumentoFACT
                self.FolioFactura = FolioFactura
                self.URLFacturas = URLFacturas

    def to_dict(self):
        return {
            "Vendedor" : self.Vendedor,
            "OrdenVenta" : self.OrdenVenta,
            "Fecha" : self.Fecha,
            "RUT" : self.RUT,
            "RazonSocial" : self.RazonSocial,
            "CardCode" : self.CardCode,
            "Nombre" : self.Nombre,
            "OrdenCompra" : self.OrdenCompra,
            "NumEntrega" : self.NumEntrega,
            "CANCELED" : self.CANCELED,
            "FechaEntrega" : self.FechaEntrega,
            "DocumentoEntrega" : self.DocumentoEntrega,
            "FolioGUIA" : self.FolioGUIA,
            "URLGuias" : self.URLGuias,
            "NumFactura" : self.NumFactura,
            "DocumentoFACT" : self.DocumentoFACT,
            "FolioFactura" : self.FolioFactura,
            "URLFacturas" : self.URLFacturas

        }


