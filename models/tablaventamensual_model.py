class TablaVentaMensual:
    def __init__(self, Ejecutivo,Cantidad,Neto,CostoNeto,ACCESORIOS,LXT,LXTOPE,BIRUMEN,XGT
                 ,Mensual,MAccesorios,MLXT,MLXTOPE,MBirumen,MXGT
                 ,Cumpl1,Cumpl2,Cumpl3,Cumpl4,Cumpl5,Cumpl6
                 ,DMensual,DAccesorios,DLXT,DLXTOPE,DBirumen,DXGT ):
            
            self.Ejecutivo = Ejecutivo
            self.Cantidad = Cantidad
            self.Neto = Neto
            self.CostoNeto = CostoNeto
            self.ACCESORIOS = ACCESORIOS
            self.LXT = LXT
            self.LXTOPE = LXTOPE
            self.BIRUMEN = BIRUMEN
            self.XGT = XGT
            self.Mensual = Mensual
            self.MAccesorios = MAccesorios
            self.MLXT = MLXT
            self.MLXTOPE = MLXTOPE
            self.MBirumen = MBirumen
            self.MXGT = MXGT
            self.Cumpl1 = Cumpl1
            self.Cumpl2 = Cumpl2
            self.Cumpl3 = Cumpl3
            self.Cumpl4 = Cumpl4
            self.Cumpl5 = Cumpl5
            self.Cumpl6 = Cumpl6
            self.DMensual = DMensual
            self.DAccesorios = DAccesorios
            self.DLXT = DLXT
            self.DLXTOPE = DLXTOPE
            self.DBirumen = DBirumen
            self.DXGT = DXGT

    def to_dict(self):
        return {
            "Ejecutivo" : self.Ejecutivo,
            "Cantidad" : self.Cantidad,
            "Neto" : self.Neto,
            "CostoNeto" : self.CostoNeto,
            "ACCESORIOS" : self.ACCESORIOS,
            "LXT" : self.LXT,
            "LXTOPE" : self.LXTOPE,
            "BIRUMEN" : self.BIRUMEN,
            "XGT" : self.XGT,
            "Mensual" : self.Mensual,
            "MAccesorios" : self.MAccesorios,
            "MLXT" : self.MLXT,
            "MLXTOPE" : self.MLXTOPE,
            "MBirumen" : self.MBirumen,
            "MXGT" : self.MXGT,
            "Cumpl1" : self.Cumpl1,
            "Cumpl2" : self.Cumpl2,
            "Cumpl3" : self.Cumpl3,
            "Cumpl4" : self.Cumpl4,
            "Cumpl5" : self.Cumpl5,
            "Cumpl6" : self.Cumpl6,
            "DMensual" : self.DMensual,
            "DAccesorios" : self.DAccesorios,
            "DLXT" : self.DLXT,
            "DLXTOPE" : self.DLXTOPE,
            "DBirumen" : self.DBirumen,
            "DXGT" : self.DXGT
        }


