class TablaVentaMensual:
    def __init__(self, Ejecutivo,Cantidad,Neto,CostoNeto,ACCESORIOS,LXT,BIRUMEN,LXTOPE,XGT
                 ,Mensual,MAccesorios,MLXT,MBirumen,MLXTOPE,MXGT
                 ,Cumpl1,Cumpl2,Cumpl3,Cumpl5,Cumpl4,Cumpl6
                 ,DMensual,DAccesorios,DLXT,DBirumen,DLXTOPE,DXGT, Llaves, MLlaves, Cumpl7):
            
            self.Ejecutivo = Ejecutivo
            self.Cantidad = Cantidad
            self.Neto = Neto
            self.CostoNeto = CostoNeto
            self.ACCESORIOS = ACCESORIOS
            self.LXT = LXT
            self.BIRUMEN = BIRUMEN
            self.LXTOPE = LXTOPE
            self.XGT = XGT
            self.Mensual = Mensual
            self.MAccesorios = MAccesorios
            self.MLXT = MLXT
            self.MBirumen = MBirumen
            self.MLXTOPE = MLXTOPE
            self.MXGT = MXGT
            self.Cumpl1 = Cumpl1
            self.Cumpl2 = Cumpl2
            self.Cumpl3 = Cumpl3
            self.Cumpl5 = Cumpl5
            self.Cumpl4 = Cumpl4
            self.Cumpl6 = Cumpl6
            self.DMensual = DMensual
            self.DAccesorios = DAccesorios
            self.DLXT = DLXT
            self.DBirumen = DBirumen
            self.DLXTOPE = DLXTOPE
            self.DXGT = DXGT
            self.Llaves = Llaves
            self.MLlaves = MLlaves
            self.Cumpl7 = Cumpl7

    def to_dict(self):
        return {
            "Ejecutivo" : self.Ejecutivo,
            "Cantidad" : self.Cantidad,
            "Neto" : self.Neto,
            "CostoNeto" : self.CostoNeto,
            "ACCESORIOS" : self.ACCESORIOS,
            "LXT" : self.LXT,
            "BIRUMEN" : self.BIRUMEN,
            "LXTOPE" : self.LXTOPE,
            "XGT" : self.XGT,
            "Mensual" : self.Mensual,
            "MAccesorios" : self.MAccesorios,
            "MLXT" : self.MLXT,
            "MBirumen" : self.MBirumen,
            "MLXTOPE" : self.MLXTOPE,
            "MXGT" : self.MXGT,
            "Cumpl1" : self.Cumpl1,
            "Cumpl2" : self.Cumpl2,
            "Cumpl3" : self.Cumpl3,
            "Cumpl5" : self.Cumpl5,
            "Cumpl4" : self.Cumpl4,
            "Cumpl6" : self.Cumpl6,
            "DMensual" : self.DMensual,
            "DAccesorios" : self.DAccesorios,
            "DLXT" : self.DLXT,
            "DBirumen" : self.DBirumen,
            "DLXTOPE" : self.DLXTOPE,
            "DXGT" : self.DXGT,
            "Llaves" : self.Llaves,
            "MLlaves" : self.MLlaves,
            "Cumpl7" : self.Cumpl7
        }


