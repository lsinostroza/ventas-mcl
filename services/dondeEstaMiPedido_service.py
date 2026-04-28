from config.conn import get_connection
from models.dondeEstaMiPedido_model import DondeEstaMiPedido

# (Este es tu método actual que trae la Entrega)

def get_dondeEstaMiPedido(cardcode, ocompra=None, fechaini=None, fechafin=None):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        if ocompra:

            query = """ Select distinct "Oferta","OC-Oferta"
                        , TO_VARCHAR(TO_DATE("FechaOferta"),'DD-MM-YYYY') as "FechaOferta"
                        ,"CardCode","Nombre","CardName","TipoDocumento","OrdenVenta","OCompra"
                        , TO_VARCHAR(TO_DATE("FechaOrden"),'DD-MM-YYYY') as "FechaOrden" 
                        , "Cobranzas","Tesoreria","FechaAutoriza","EstatusPicking","NumEntrega","CANCELED","FechaEntrega"
                        , case when ifnull("FolioGUIA",0)=0 then 0 else "FolioGUIA" end "FolioGUIA"
                        ,"U_PGX_VAS","U_GeneraDTE"
                        , case when ifnull("FolioFactura",0)=0 then 0 else "FolioFactura" end "FolioFactura"
                        , Case 		
                            When ifnull("Oferta",0) <>0 and ifnull("OrdenVenta",0) = 0 Then 1 
                            When ifnull("Oferta",0) <>0 and ifnull("OrdenVenta",0) <> 0 and ifnull("EstatusPicking",'')='' then 2
                            When "EstatusPicking" not in ('Liberado','Cerrado') and ifnull("NumEntrega",0)=0 then 3
                            When "Cobranzas"='Rechazado' then 4 
                            When "EstatusPicking" in ('Liberado','Cerrado') and (ifnull("FolioGUIA",0) = 0 and ifnull("FolioFactura",0)=0) then 5
                            When ifnull("TransporteInforma",'')='' and (ifnull("FolioGUIA",0) <>0 OR ifnull("FolioFactura",0)<>0) then 6 
                            When ifnull("TransporteInforma",'')='' and (ifnull("FolioGUIA",0) =0 and ifnull("FolioFactura",0)<>0) Then 6
                            When ifnull("TransporteInforma",'')='' and (ifnull("FolioGUIA",0) <>0 OR ifnull("FolioFactura",0)=0) Then 6 
                            When ifnull("TransporteInforma",'') not in ('Entrega Completa','Entrega Parcial') and (ifnull("FolioGUIA",0)<>0 OR ifnull("FolioFactura",0)<>0) Then 7
                            When "TransporteInforma" in ('Entrega Completa','Entrega Parcial') and (ifnull("FolioGUIA",0)<>0 OR ifnull("FolioFactura",0)<>0) Then 8
                        End "EstadoPedido"    
                        , case when ifnull("TransporteInforma",'')='' Then 'No Informado' 
                        	when "TransporteInforma" in ('Inicial','Confirmado','Despacho Troncal','Recepción CD Agencia') Then 'Preparando Ruta' 
                        	when "TransporteInforma" in ('Anulado','ELIMINADO') Then 'No Informado' 
                        	else "TransporteInforma" end as "TRSINFO" 
                        , TO_VARCHAR(TO_DATE("FechaEntregaTransporte"),'DD-MM-YYYY') as "FechaEntregaTransporte"  
                        , "FechaFactura" 
                        , case when ifnull("FolioPicking",0)=0 Then 0 else "FolioPicking" end as "FolioPicking" 
                        , "URLGuia"
                        , "URLFactura" 
                        , "URLTransporte" 
                        from "CLPRDMAKITA"."MCL_vDondeEstaMiPedido" 
                        Where "CardCode" = ?  and "OCompra" like ? 
                    """
                
            cursor.execute(query, (cardcode,f"%{ocompra}%"))

        elif fechaini and fechafin:

            query = """ Select distinct "Oferta","OC-Oferta"
                        , TO_VARCHAR(TO_DATE("FechaOferta"),'DD-MM-YYYY') as "FechaOferta" 
                        , "CardCode","Nombre","CardName","TipoDocumento","OrdenVenta","OCompra"
                        , TO_VARCHAR(TO_DATE("FechaOrden"),'DD-MM-YYYY') as "FechaOrden" 
                        ,"Cobranzas","Tesoreria","FechaAutoriza","EstatusPicking","NumEntrega","CANCELED","FechaEntrega"
                        , case when ifnull("FolioGUIA",0)=0 then 0 else "FolioGUIA" end "FolioGUIA"
                        ,"U_PGX_VAS","U_GeneraDTE"
                        , case when ifnull("FolioFactura",0)=0 then 0 else "FolioFactura" end "FolioFactura"
                        , Case 		
                            When ifnull("Oferta",0) <>0 and ifnull("OrdenVenta",0) = 0 Then 1 
                            When ifnull("Oferta",0) <>0 and ifnull("OrdenVenta",0) <> 0 and ifnull("EstatusPicking",'')='' then 2
                            When "EstatusPicking" not in ('Liberado','Cerrado') and ifnull("NumEntrega",0)=0 then 3
                            When "Cobranzas"='Rechazado' then 4 
                            
                            When "EstatusPicking" in ('Liberado','Cerrado') and (ifnull("FolioGUIA",0) = 0 and ifnull("FolioFactura",0)=0) then 5
                            
                            When ifnull("TransporteInforma",'')='' and (ifnull("FolioGUIA",0) <>0 OR ifnull("FolioFactura",0)<>0) then 6 
                            When ifnull("TransporteInforma",'')='' and (ifnull("FolioGUIA",0) =0 and ifnull("FolioFactura",0)<>0) Then 6
                            When ifnull("TransporteInforma",'')='' and (ifnull("FolioGUIA",0) <>0 OR ifnull("FolioFactura",0)=0) Then 6 
                            When ifnull("TransporteInforma",'') not in ('Entrega Completa','Entrega Parcial') and (ifnull("FolioGUIA",0)<>0 OR ifnull("FolioFactura",0)<>0) Then 7
                            When "TransporteInforma" in ('Entrega Completa','Entrega Parcial') and (ifnull("FolioGUIA",0)<>0 OR ifnull("FolioFactura",0)<>0) Then 8
                        End "EstadoPedido"    
                        , case when ifnull("TransporteInforma",'')='' Then 'No Informado' 
                        	when "TransporteInforma" in ('Inicial','Confirmado','Despacho Troncal','Recepción CD Agencia') Then 'Preparando Ruta' 
                        	when "TransporteInforma" = 'Anulado' Then 'No Programado' 
                        	else "TransporteInforma" end as "TRSINFO" 
                        , TO_VARCHAR(TO_DATE("FechaEntregaTransporte"),'DD-MM-YYYY') as "FechaEntregaTransporte"  
                        , "FechaFactura" 
                        , case when ifnull("FolioPicking",0)=0 Then 0 else "FolioPicking" end as "FolioPicking" 
                        , "URLGuia"
                        , "URLFactura"
                        , "URLTransporte" 
                        from "CLPRDMAKITA"."MCL_vDondeEstaMiPedido" 
                        Where "CardCode" = ? 
                        and "FechaOferta" >= ? and "FechaOferta"<= ? 
                    """
                
            cursor.execute(query, (cardcode,fechaini,fechafin))

        else:

            query = """ Select distinct "Oferta","OC-Oferta"
                        , TO_VARCHAR(TO_DATE("FechaOferta"),'DD-MM-YYYY') as "FechaOferta"
                        , "CardCode","Nombre","CardName","TipoDocumento","OrdenVenta","OCompra"
                        , TO_VARCHAR(TO_DATE("FechaOrden"),'DD-MM-YYYY') as "FechaOrden" 
                        , "Cobranzas","Tesoreria","FechaAutoriza","EstatusPicking","NumEntrega","CANCELED","FechaEntrega"
                        , case when ifnull("FolioGUIA",0)=0 then 0 else "FolioGUIA" end "FolioGUIA"
                        ,"U_PGX_VAS","U_GeneraDTE"
                        , case when ifnull("FolioFactura",0)=0 then 0 else "FolioFactura" end "FolioFactura"
                        , Case 		
                            When ifnull("Oferta",0) <>0 and ifnull("OrdenVenta",0) = 0 Then 1 
                            When ifnull("Oferta",0) <>0 and ifnull("OrdenVenta",0) <> 0 and ifnull("EstatusPicking",'')='' then 2
                            When "EstatusPicking" not in ('Liberado','Cerrado') and ifnull("NumEntrega",0)=0 then 3
                            When "Cobranzas"='Rechazado' then 4 
                            
                            When "EstatusPicking" in ('Liberado','Cerrado') and (ifnull("FolioGUIA",0) = 0 and ifnull("FolioFactura",0)=0) then 5
                            
                            When ifnull("TransporteInforma",'')='' and (ifnull("FolioGUIA",0) <>0 OR ifnull("FolioFactura",0)<>0) then 6 
                            When ifnull("TransporteInforma",'')='' and (ifnull("FolioGUIA",0) =0 and ifnull("FolioFactura",0)<>0) Then 6
                            When ifnull("TransporteInforma",'')='' and (ifnull("FolioGUIA",0) <>0 OR ifnull("FolioFactura",0)=0) Then 6 
                            When ifnull("TransporteInforma",'') not in ('Entrega Completa','Entrega Parcial') and (ifnull("FolioGUIA",0)<>0 OR ifnull("FolioFactura",0)<>0) Then 7
                            When "TransporteInforma" in ('Entrega Completa','Entrega Parcial') and (ifnull("FolioGUIA",0)<>0 OR ifnull("FolioFactura",0)<>0) Then 8
                        End "EstadoPedido"    

                        , case when ifnull("TransporteInforma",'')='' Then 'No Informado' 
                        	when "TransporteInforma" in ('Inicial','Confirmado','Despacho Troncal','Recepción CD Agencia') Then 'Preparando Ruta' 
                        	when "TransporteInforma" = 'Anulado' Then 'No Programado' 
                        	else "TransporteInforma" end as "TRSINFO" 
                        , TO_VARCHAR(TO_DATE("FechaEntregaTransporte"),'DD-MM-YYYY') as "FechaEntregaTransporte"  
                        , "FechaFactura" 
                        , case when ifnull("FolioPicking",0)=0 Then 0 else "FolioPicking" end as "FolioPicking" 
                        , "URLGuia"
                        , "URLFactura"
                        , "URLTransporte" 
                        from "CLPRDMAKITA"."MCL_vDondeEstaMiPedido" 
                        Where "FechaOferta" BETWEEN ADD_DAYS(CURRENT_DATE, -90) AND CURRENT_DATE 
                        and "CardCode" = ? 
                    """
                
            cursor.execute(query, (cardcode,))


#        rows = cursor.fetchall()
#        pedidos = [DondeEstaMiPedido(*row).to_dict() for row in rows]

        rows = cursor.fetchall()
        pedidos_dict = {}

        for row in rows:
            (
                oferta, oc_oferta, fecha_oferta, cardcode, nombre, cardname,
                tipodoc, ordenventa, ocompra, fechaorden,
                cobranzas, tesoreria, fechaautoriza, estatuspicking,
                numentrega, canceled, fechaentrega,
                folioguia, u_pgx_vas, u_generadte,
                foliofactura, estadopedido, trsinfo,
                fechaentregatransporte, fechafactura,
                foliopicking, urlguia, urlfactura, urltransporte
            ) = row

            clave = ordenventa if ordenventa else oferta

            if clave not in pedidos_dict:
                pedidos_dict[clave] = {
                    "Oferta": oferta,
                    "FechaOferta": fecha_oferta,
                    "OrdenVenta": ordenventa,
                    "OCompra": ocompra,
                    "CardCode": cardcode,
                    "CardName": cardname,
                    "FechaOrden": fechaorden,
                    "EstadoPedido": estadopedido,
                    "NumEntrega": numentrega,
                    "FolioGUIA": folioguia,
                    "FolioFactura": foliofactura,
                    "FechaEntrega": fechaentrega,
                    "FechaFactura": fechafactura,
                    "TRSINFO": trsinfo,
                    "URLGuia": urlguia,
                    "URLFactura": urlfactura,
                    "URLTransporte": urltransporte,
                    "FechaEntregaTransporte": fechaentregatransporte,
                    "Pickings": []
                }

            # Agregamos cada picking
            pedidos_dict[clave]["Pickings"].append({
                "EstatusPicking": estatuspicking,
                "FolioPicking": foliopicking,
            })

####
        cursor.close()
        conn.close()

        return list(pedidos_dict.values()) if pedidos_dict else None

    except Exception as e:
        raise Exception(f"Error al obtener Ordenes de Compra: {str(e)}")
    