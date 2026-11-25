from config.connSQL import get_connectionSQL
from models.tablaventamensual_model import TablaVentaMensual

def get_tablaventamensual(mes=None, ano=None):
    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()


        if mes and ano:

            query = """ Select distinct v.Ejecutivo, sum(v.Cantidad) as 'Cantidad', sum(v.Neto) as 'Neto', sum(v.CostoNeto) as 'CostoNeto', sum(v.ACCESORIOS) as 'ACCESORIOS'
                , sum(v.LXT) as 'LXT', sum(v.LXTOPE) as 'LXTOPE', sum(v.BIRUMEN) as 'BIRUMEN', sum(v.XGT) as 'XGT'
                , m.Mensual, m.Accesorios as 'MAccesorios', m.Lithium as 'MLXT', m.LithiumOPE as 'MLXTOPE', m.Birumen as 'MBirumen', m.XGT as 'MXGT' 
                , case when sum(v.Neto)=0 or m.mensual=0 then 0 else round((sum(v.Neto)/m.mensual) * 100,2) end as 'Cumpl1'
                , case when sum(v.accesorios)=0 or m.accesorios=0 then 0 else round((sum(v.accesorios)/m.accesorios) * 100,2)  end as 'Cumpl2'
                , case when sum(v.lxt)=0 or m.lithium=0 then 0 else round((sum(v.LXT)/m.Lithium) * 100,2)  end as 'Cumpl3'
                , case when sum(v.lxtope)=0 or m.lithiumope=0 then 0 else round((sum(v.LXTOPE)/m.LithiumOPE)* 100,2)  end as 'Cumpl4'
                , case when sum(v.birumen)=0 or m.birumen=0 then 0 else round((sum(v.birumen)/m.birumen) * 100,2)  end as 'Cumpl5'
                , case when sum(v.xgt)=0 or m.xgt=0 then 0 else round((sum(v.xgt)/m.xgt) * 100,2)   end as 'Cumpl6'
                , d.Mensual as 'DMensual', d.Accesorios as 'DAccesorios', d.LXT as 'DLXT', d.Birumen as 'DBirumen', d.LXTOPE as 'DLXTOPE', d.XGT as 'DXGT'
                , sum(v.Llaves) as 'Llaves', m.LlavesImpacto as 'MLlavesImpacto', case when sum(v.llaves)=0 or m.LlavesImpacto=0 then 0 else round((sum(v.Llaves)/m.LlavesImpacto) * 100,2)   end as 'Cumpl7'
                from SAP.dbo.v_VentasEjecutivo v 
                LEFT JOIN SAP.dbo.MetaMensualSAP m on v.ejecutivo=m.ejecutivo and m.Mes = ? and m.Ano = ? 
                LEFT JOIN SAP.dbo.DocumentoxFacturar d on d.Ejecutivo=v.Ejecutivo and d.Mes= ? and d.Ano = ? 
                Where month(v.Fecha) = ? and year(v.Fecha) = ? 
                Group By v.Ejecutivo, m.Mensual, m.Accesorios, m.Lithium, m.LithiumOPE, m.Birumen, m.XGT, m.LlavesImpacto 
                , d.Mensual, d.Accesorios, d.LXT, d.LXTOPE, d.Birumen, d.XGT 
                """
        
            cursor.execute(query, (mes, ano, mes, ano, mes, ano))

        else:

            query = """ Select distinct v.Ejecutivo, sum(v.Cantidad) as 'Cantidad', sum(v.Neto) as 'Neto', sum(v.CostoNeto) as 'CostoNeto', sum(v.ACCESORIOS) as 'ACCESORIOS'
                , sum(v.LXT) as 'LXT', sum(v.LXTOPE) as 'LXTOPE', sum(v.BIRUMEN) as 'BIRUMEN', sum(v.XGT) as 'XGT'
                , m.Mensual, m.Accesorios as 'MAccesorios', m.Lithium as 'MLXT', m.LithiumOPE as 'MLXTOPE', m.Birumen as 'MBirumen', m.XGT as 'MXGT' 
                , case when sum(v.Neto)=0 or m.mensual=0 then 0 else round((sum(v.Neto)/m.mensual) * 100,2) end as 'Cumpl1'
                , case when sum(v.accesorios)=0 or m.accesorios=0 then 0 else round((sum(v.accesorios)/m.accesorios) * 100,2)  end as 'Cumpl2'
                , case when sum(v.lxt)=0 or m.lithium=0 then 0 else round((sum(v.LXT)/m.Lithium) * 100,2)  end as 'Cumpl3'
                , case when sum(v.lxtope)=0 or m.lithiumope=0 then 0 else round((sum(v.LXTOPE)/m.LithiumOPE)* 100,2)  end as 'Cumpl4'
                , case when sum(v.birumen)=0 or m.birumen=0 then 0 else round((sum(v.birumen)/m.birumen) * 100,2)  end as 'Cumpl5'
                , case when sum(v.xgt)=0 or m.xgt=0 then 0 else round((sum(v.xgt)/m.xgt) * 100,2)   end as 'Cumpl6'
                , d.Mensual as 'DMensual', d.Accesorios as 'DAccesorios', d.LXT as 'DLXT', d.Birumen as 'DBirumen', d.LXTOPE as 'DLXTOPE', d.XGT as 'DXGT'
                , sum(v.Llaves) as 'Llaves', m.LlavesImpacto as 'MLlavesImpacto', case when sum(v.llaves)=0 or m.LlavesImpacto=0 then 0 else round((sum(v.Llaves)/m.LlavesImpacto) * 100,2)   end as 'Cumpl7'
                from SAP.dbo.v_VentasEjecutivo v 
                LEFT JOIN SAP.dbo.MetaMensualSAP m on v.ejecutivo=m.ejecutivo and m.Mes = month(getdate()) and m.Ano = year(getdate()) 
                LEFT JOIN SAP.dbo.DocumentoxFacturar d on d.Ejecutivo=v.Ejecutivo and d.Mes= month(getdate()) and d.Ano = year(getdate()) 
                Where month(v.Fecha) = month(getdate()) and year(v.Fecha) = year(getdate()) 
                Group By v.Ejecutivo, m.Mensual, m.Accesorios, m.Lithium, m.LithiumOPE, m.Birumen, m.XGT, m.LlavesImpacto 
                , d.Mensual, d.Accesorios, d.LXT, d.LXTOPE, d.Birumen, d.XGT 
                """
            
            cursor.execute(query)

        rows = cursor.fetchall()
        tblventames = [TablaVentaMensual(*row).to_dict() for row in rows]

        cursor.close()
        conn.close()

        return tblventames if tblventames else None

    except Exception as e:
        raise Exception(f"Error al obtener Venta Mensual de Ejecutivos: {str(e)}")