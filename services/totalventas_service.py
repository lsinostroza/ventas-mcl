from config.connSQL import get_connectionSQL
from models.totalventas_model import TotalVentas

# (Este es tu método actual que trae la Entrega)

def get_totalventas(ejecutivo, mes=None, ano=None):
    try:
        conn = get_connectionSQL()
        cursor = conn.cursor()


        if mes and ano:

            query = """ Select distinct v.Ejecutivo, sum(v.Cantidad) as 'Cantidad', sum(v.Neto) as 'Neto', sum(v.CostoNeto) as 'Costoneto', sum(v.ACCESORIOS) as 'ACCESORIOS'
                , sum(v.LXT) as 'LXT', sum(v.LXTOPE) as 'LXTOPE', sum(v.BIRUMEN) as 'BIRUMEN', sum(v.XGT) as 'XGT'
                , m.Mensual, m.Accesorios as 'MAccesorios', m.Lithium as 'MLXT', m.LithiumOPE as 'MLXTOPE', m.Birumen as 'MBirumen', m.XGT as 'MXGT' 
                , case when sum(v.Neto)=0 or m.mensual=0 then 0 else round((sum(v.Neto)/m.mensual) * 100,2) end as 'Cumpl1'
                , case when sum(v.accesorios)=0 or m.accesorios=0 then 0 else round((sum(v.accesorios)/m.accesorios) * 100,2)  end as 'Cumpl2'
                , case when sum(v.lxt)=0 or m.lithium=0 then 0 else round((sum(v.LXT)/m.Lithium) * 100,2)  end as 'Cumpl3'
                , case when sum(v.lxtope)=0 or m.lithiumope=0 then 0 else round((sum(v.LXTOPE)/m.LithiumOPE)* 100,2)  end as 'Cumpl4'
                , case when sum(v.birumen)=0 or m.birumen=0 then 0 else round((sum(v.birumen)/m.birumen) * 100,2)  end as 'Cumpl5'
                , case when sum(v.xgt)=0 or m.xgt=0 then 0 else round((sum(v.xgt)/m.xgt) * 100,2)   end as 'Cumpl6'
                , sum(v.Llaves) as 'Llaves', m.LlavesImpacto as 'MLlavesImpacto', case when sum(v.llaves)=0 or m.LlavesImpacto=0 then 0 else round((sum(v.Llaves)/m.LlavesImpacto) * 100,2)   end as 'Cumpl7' 
                from SAP.dbo.v_VentasEjecutivo v
                LEFT JOIN SAP.dbo.MetaMensualSAP m on v.ejecutivo=m.ejecutivo and m.Mes = ? and m.Ano = ? 
                Where v.Ejecutivo = ? 
                and month(v.Fecha) = ? and year(v.Fecha) = ? 
                Group By v.Ejecutivo, m.Mensual, m.Accesorios, m.Lithium, m.LithiumOPE, m.Birumen, m.XGT, m.LlavesImpacto """
        
            cursor.execute(query, (mes, ano, ejecutivo, mes, ano))

        else:

            query = """ Select distinct v.Ejecutivo, sum(v.Cantidad) as 'Cantidad', sum(v.Neto) as 'Neto', sum(v.CostoNeto) as 'Costoneto', sum(v.ACCESORIOS) as 'ACCESORIOS'
                , sum(v.LXT) as 'LXT', sum(v.LXTOPE) as 'LXTOPE', sum(v.BIRUMEN) as 'BIRUMEN', sum(v.XGT) as 'XGT'
                , m.Mensual, m.Accesorios as 'MAccesorios', m.Lithium as 'MLXT', m.LithiumOPE as 'MLXTOPE', m.Birumen as 'MBirumen', m.XGT as 'MXGT' 
                , case when sum(v.Neto)=0 or m.mensual=0 then 0 else round((sum(v.Neto)/m.mensual) * 100,2) end as 'Cumpl1'
                , case when sum(v.accesorios)=0 or m.accesorios=0 then 0 else round((sum(v.accesorios)/m.accesorios) * 100,2)  end as 'Cumpl2'
                , case when sum(v.lxt)=0 or m.lithium=0 then 0 else round((sum(v.LXT)/m.Lithium) * 100,2)  end as 'Cumpl3'
                , case when sum(v.lxtope)=0 or m.lithiumope=0 then 0 else round((sum(v.LXTOPE)/m.LithiumOPE)* 100,2)  end as 'Cumpl4'
                , case when sum(v.birumen)=0 or m.birumen=0 then 0 else round((sum(v.birumen)/m.birumen) * 100,2)  end as 'Cumpl5'
                , case when sum(v.xgt)=0 or m.xgt=0 then 0 else round((sum(v.xgt)/m.xgt) * 100,2)   end as 'Cumpl6'
                , sum(v.Llaves) as 'Llaves', m.LlavesImpacto as 'MLlavesImpacto', case when sum(v.llaves)=0 or m.LlavesImpacto=0 then 0 else round((sum(v.Llaves)/m.LlavesImpacto) * 100,2)   end as 'Cumpl7' 
                from SAP.dbo.v_VentasEjecutivo v
                LEFT JOIN SAP.dbo.MetaMensualSAP m on v.ejecutivo=m.ejecutivo and m.Mes=month(getdate()) and m.Ano=year(getdate())
                Where 
                v.Fecha>=DATEADD(mm,DATEDIFF(mm,0,cast(GETDATE() as datetime)),0) 
                and v.Fecha<=cast(getdate() as datetime) 
                and v.Ejecutivo = ? 
                Group By v.Ejecutivo, m.Mensual, m.Accesorios, m.Lithium, m.LithiumOPE, m.Birumen, m.XGT, m.LlavesImpacto """
            
            cursor.execute(query, (ejecutivo))

        rows = cursor.fetchall()
        totalventas = [TotalVentas(*row).to_dict() for row in rows]

        cursor.close()
        conn.close()

        return totalventas if totalventas else None

    except Exception as e:
        raise Exception(f"Error al obtener Ventas de Ejecutivo: {str(e)}")