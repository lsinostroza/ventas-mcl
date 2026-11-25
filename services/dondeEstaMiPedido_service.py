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

            # 1. Inicializar la Orden de Venta / Oferta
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
                    # Usamos diccionarios temporales para deduplicar automáticamente
                    "_pickings": {},
                    "_guias": {},
                    "_facturas": {}
                }

            pedido = pedidos_dict[clave]

            # 2. Agrupar Pickings únicos (llave = foliopicking)
            if foliopicking:
                pedido["_pickings"][foliopicking] = {
                    "FolioPicking": foliopicking,
                    "EstatusPicking": estatuspicking,
                }

            # 3. Agrupar Entregas / Guías únicas (llave = folioguia o numentrega)
            clave_guia = folioguia if folioguia else numentrega
            if clave_guia:
                if clave_guia not in pedido["_guias"]:
                    pedido["_guias"][clave_guia] = {
                        "NumEntrega": numentrega,
                        "FolioGUIA": folioguia,
                        "FechaEntrega": fechaentrega,
                        "URLGuia": urlguia,
                        # "Canceled": canceled,
                        "_transporte": set(), # Almacenará tuplas únicas (trsinfo, urltransporte, fechaentregatransporte)
                        "_facturas_asociadas": set()
                    }

                # Si esta fila trae información de transporte asociada a la guía, la agregamos al set
                if trsinfo or urltransporte or fechaentregatransporte:
                    pedido["_guias"][clave_guia]["_transporte"].add(
                        (trsinfo, urltransporte, fechaentregatransporte)
                    )

                # Si esta fila trae una factura asociada a esta guía, la vinculamos
                if foliofactura:
                    pedido["_guias"][clave_guia]["_facturas_asociadas"].add(foliofactura)

            # 4. Agrupar Facturas únicas a nivel de orden (llave = foliofactura)
            if foliofactura:
                if foliofactura not in pedido["_facturas"]:
                    pedido["_facturas"][foliofactura] = {
                        "FolioFactura": foliofactura,
                        "FechaFactura": fechafactura,
                        "URLFactura": urlfactura,
                        "_guias_asociadas": set()
                    }

                # Si esta fila trae una guía asociada a esta factura, la vinculamos
                if folioguia:
                    pedido["_facturas"][foliofactura]["_guias_asociadas"].add(folioguia)


        # 5. Transformar los diccionarios internos y sets en listas limpias para el JSON final
        resultado_final = []
        for pedido in pedidos_dict.values():
            pedido["Pickings"] = list(pedido.pop("_pickings").values())
            
            # Limpiar guías: convertir sets de facturas y transporte a listas
            guias_limpias = []
            for g in pedido.pop("_guias").values():
                g["FacturasAsociadas"] = sorted(list(g.pop("_facturas_asociadas")))
                
                # Transformar el set de tuplas de transporte a una lista de diccionarios
                transportes_set = g.pop("_transporte")
                g["Transporte"] = [
                    {
                        "TRSINFO": t[0],
                        "URLTransporte": t[1],
                        "FechaEntregaTransporte": t[2]
                    }
                    for t in sorted(transportes_set, key=lambda x: (x[2] or "", x[0] or ""))
                ]
                
                guias_limpias.append(g)
            pedido["Guias"] = guias_limpias

            # Limpiar facturas y convertir su set de guías a lista
            facturas_limpias = []
            for f in pedido.pop("_facturas").values():
                f["GuiasAsociadas"] = sorted(list(f.pop("_guias_asociadas")))
                facturas_limpias.append(f)
            pedido["Facturas"] = facturas_limpias

            resultado_final.append(pedido)

        
        # pedidos_dict = {}

        # for row in rows:
        #     (
        #         oferta, oc_oferta, fecha_oferta, cardcode, nombre, cardname,
        #         tipodoc, ordenventa, ocompra, fechaorden,
        #         cobranzas, tesoreria, fechaautoriza, estatuspicking,
        #         numentrega, canceled, fechaentrega,
        #         folioguia, u_pgx_vas, u_generadte,
        #         foliofactura, estadopedido, trsinfo,
        #         fechaentregatransporte, fechafactura,
        #         foliopicking, urlguia, urlfactura, urltransporte
        #     ) = row

        #     clave = ordenventa if ordenventa else oferta

        #     # 1. Inicializar la Orden de Venta / Oferta
        #     if clave not in pedidos_dict:
        #         pedidos_dict[clave] = {
        #             "Oferta": oferta,
        #             "FechaOferta": fecha_oferta,
        #             "OrdenVenta": ordenventa,
        #             "OCompra": ocompra,
        #             "CardCode": cardcode,
        #             "CardName": cardname,
        #             "FechaOrden": fechaorden,
        #             "EstadoPedido": estadopedido,
        #             "TRSINFO": trsinfo,
        #             "URLTransporte": urltransporte,
        #             "FechaEntregaTransporte": fechaentregatransporte,
        #             # Usamos diccionarios temporales para deduplicar automáticamente
        #             "_pickings": {},
        #             "_guias": {},
        #             "_facturas": {}
        #         }

        #     pedido = pedidos_dict[clave]

        #     # 2. Agrupar Pickings únicos (llave = foliopicking)
        #     if foliopicking:
        #         pedido["_pickings"][foliopicking] = {
        #             "FolioPicking": foliopicking,
        #             "EstatusPicking": estatuspicking,
        #         }

        #     # 3. Agrupar Entregas / Guías únicas (llave = folioguia o numentrega)
        #     # Usamos folioguia como llave principal (o numentrega si aún no tiene folio SII)
        #     clave_guia = folioguia if folioguia else numentrega
        #     if clave_guia:
        #         if clave_guia not in pedido["_guias"]:
        #             pedido["_guias"][clave_guia] = {
        #                 "NumEntrega": numentrega,
        #                 "FolioGUIA": folioguia,
        #                 "FechaEntrega": fechaentrega,
        #                 "URLGuia": urlguia,
        #                 # "Canceled": canceled,
        #                 "_transporte": set(), # Para saber qué transporte(s) entregaron esta guía
        #                 "_facturas_asociadas": set() # Para saber qué factura(s) pagaron esta guía
        #             }

            
        #         # Si esta fila trae una factura asociada a esta guía, la vinculamos
        #         if foliofactura:
        #             pedido["_guias"][clave_guia]["_facturas_asociadas"].add(foliofactura)

        #     # 4. Agrupar Facturas únicas a nivel de orden (llave = foliofactura)
        #     if foliofactura:
        #         if foliofactura not in pedido["_facturas"]:
        #             pedido["_facturas"][foliofactura] = {
        #                 "FolioFactura": foliofactura,
        #                 "FechaFactura": fechafactura,
        #                 "URLFactura": urlfactura,
        #                 "_guias_asociadas": set() # Para saber qué guía(s) consolidó esta factura
        #             }

        #         # Si esta fila trae una guía asociada a esta factura, la vinculamos
        #         if folioguia:
        #             pedido["_facturas"][foliofactura]["_guias_asociadas"].add(folioguia)



        # # 5. Transformar los diccionarios internos en listas limpias para el JSON final
        # resultado_final = []
        # for pedido in pedidos_dict.values():
        #     pedido["Pickings"] = list(pedido.pop("_pickings").values())
            
        #     # Limpiar guías y convertir su set de facturas a lista
        #     guias_limpias = []
        #     for g in pedido.pop("_guias").values():
        #         g["FacturasAsociadas"] = sorted(list(g.pop("_facturas_asociadas")))
        #         guias_limpias.append(g)
        #     pedido["Guias"] = guias_limpias

        #     # Limpiar facturas y convertir su set de guías a lista
        #     facturas_limpias = []
        #     for f in pedido.pop("_facturas").values():
        #         f["GuiasAsociadas"] = sorted(list(f.pop("_guias_asociadas")))
        #         facturas_limpias.append(f)
        #     pedido["Facturas"] = facturas_limpias

        #     resultado_final.append(pedido)


        #################################################################
        # for row in rows:
        #     (
        #         oferta, oc_oferta, fecha_oferta, cardcode, nombre, cardname,
        #         tipodoc, ordenventa, ocompra, fechaorden,
        #         cobranzas, tesoreria, fechaautoriza, estatuspicking,
        #         numentrega, canceled, fechaentrega,
        #         folioguia, u_pgx_vas, u_generadte,
        #         foliofactura, estadopedido, trsinfo,
        #         fechaentregatransporte, fechafactura,
        #         foliopicking, urlguia, urlfactura, urltransporte
        #     ) = row

        #     clave = ordenventa if ordenventa else oferta

        #     if clave not in pedidos_dict:
        #         pedidos_dict[clave] = {
        #             "Oferta": oferta,
        #             "FechaOferta": fecha_oferta,
        #             "OrdenVenta": ordenventa,
        #             "OCompra": ocompra,
        #             "CardCode": cardcode,
        #             "CardName": cardname,
        #             "FechaOrden": fechaorden,
        #             "EstadoPedido": estadopedido,
        #             "NumEntrega": numentrega,
        #             "Guias": [],
        #             "FolioFactura": foliofactura,
        #             "FechaEntrega": fechaentrega,
        #             "FechaFactura": fechafactura,
        #             "TRSINFO": trsinfo,
        #             "URLGuia": urlguia,
        #             "URLFactura": urlfactura,
        #             "URLTransporte": urltransporte,
        #             "FechaEntregaTransporte": fechaentregatransporte,
        #             "Pickings": []
        #         }

            # Agregamos cada picking
            # pedidos_dict[clave]["Pickings"].append({
            #     "EstatusPicking": estatuspicking,
            #     "FolioPicking": foliopicking,
            # })




        cursor.close()
        conn.close()

        return list(pedidos_dict.values()) if pedidos_dict else None

    except Exception as e:
        raise Exception(f"Error al obtener Ordenes de Compra: {str(e)}")
    