class DondeEstaMiPedido:
    def __init__(self, Oferta,OC_Oferta,FechaOferta,CardCode,Nombre,CardName,TipoDocumento,OrdenVenta,OCompra
	,FechaOrden,Cobranzas,Tesoreria,FechaAutoriza,EstatusPicking,NumEntrega,CANCELED,FechaEntrega,FolioGUIA,
    U_PGX_VAS,U_GeneraDTE,FolioFactura,EstadoPedido, TrsInfo, FechaEntregaTransporte, FechaFactura, FolioPicking,
    URLGuia, URLFactura, URLTransporte):
                
            self.Oferta = Oferta
            self.OC_Oferta = OC_Oferta
            self.FechaOferta = FechaOferta
            self.CardCode = CardCode
            self.Nombre = Nombre
            self.CardName = CardName
            self.TipoDocumento = TipoDocumento
            self.OrdenVenta = OrdenVenta
            self.OCompra = OCompra
            self.FechaOrden = FechaOrden
            self.Cobranzas = Cobranzas
            self.Tesoreria = Tesoreria
            self.FechaAutoriza = FechaAutoriza
            self.EstatusPicking = EstatusPicking
            self.NumEntrega = NumEntrega
            self.CANCELED = CANCELED
            self.FechaEntrega = FechaEntrega
            self.FolioGUIA = FolioGUIA
            self.U_PGX_VAS = U_PGX_VAS
            self.U_GeneraDTE = U_GeneraDTE
            self.FolioFactura = FolioFactura
            self.EstadoPedido = EstadoPedido
            self.TrsInfo = TrsInfo
            self.FechaEntregaTransporte = FechaEntregaTransporte    
            self.FechaFactura = FechaFactura    
            self.FolioPicking = FolioPicking
            self.URLGuia = URLGuia
            self.URLFactura = URLFactura
            self.URLTransporte = URLTransporte
    
    def to_dict(self):
        return {
            "Oferta" : self.Oferta,
            "OCOferta" : self.OC_Oferta,
            "FechaOferta" : self.FechaOferta,
            "CardCode" : self.CardCode,
            "Nombre" : self.Nombre,
            "CardName" : self.CardName,
            "TipoDocumento" : self.TipoDocumento,
            "OrdenVenta" : self.OrdenVenta,
            "OCompra" : self.OCompra,
            "FechaOrden" : self.FechaOrden,
            "Cobranzas" : self.Cobranzas,
            "Tesoreria" : self.Tesoreria,
            "FechaAutoriza" : self.FechaAutoriza,
            "EstatusPicking" : self.EstatusPicking,
            "NumEntrega" : self.NumEntrega,
            "CANCELED" : self.CANCELED,
            "FechaEntrega" : self.FechaEntrega,
            "FolioGUIA" : self.FolioGUIA,
            "VAS" : self.U_PGX_VAS,
            "GeneraDTE" : self.U_GeneraDTE,
            "FolioFactura" : self.FolioFactura,
            "EstadoPedido" :  self.EstadoPedido,
            "TrsInfo" : self.TrsInfo,
            "FechaEntregaTransporte" : self.FechaEntregaTransporte, 
            "FechaFactura" : self.FechaFactura,
            "FolioPicking" : self.FolioPicking,
            "URLGuia" : self.URLGuia,
            "URLFactura" : self.URLFactura,
            "URLTransporte" : self.URLTransporte

        }


