import threading
import os, sys
import time    
from flask import Flask, request, jsonify, g
from flask_cors import CORS
from dotenv import load_dotenv
from werkzeug.middleware.proxy_fix import ProxyFix
from routes.ventas_route import ventas_bp
from routes.totalventas_route import totalventas_bp
from routes.disponibilidad_route import disponibilidad_bp
from routes.disponibilidadSN_route import disponibilidadSN_bp
from routes.disponibilidadSP_route import disponibilidadSP_bp
from routes.categoriaproducto_route import categoriasprod_bp
from routes.seguimientopedidos_route import seguirpedidos_bp
from routes.clientes_route import clientes_bp
from routes.masteritem_route import masteritem_bp
from routes.itemprecio_route import itemprecio_bp
from routes.disponibilidadST_route import disponibilidadST_bp
from routes.documentoxfacturar_route import docsxfacturar_bp
from routes.tablaventamensual_route import tblventames_bp
from routes.dondeEstaMiPedido_route import dondestaMiPedido_bp
from routes.mcc_documentoPDFJPG_route import mcc_documento_bp
from routes.authenticate_route import auth_bp

# from routes.numeroslpn_route import numeroslpn_bp
from utils.logger import configurar_logger
import os
import jwt  
import datetime
from functools import lru_cache
from collections import OrderedDict

# Cargar variables de entorno
load_dotenv()
logger = configurar_logger()
api_name = os.getenv("API_NAME", "API Ventas MCL")

internal_api_key = os.getenv("API_KEY")

def create_app ():

    app = Flask(__name__)

    # Trust one proxy in front of us (adjust x_* if you chain more proxies)
    app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1, x_port=1)

    # CORS: adjust origins for producción
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    @app.before_request
    def log_remote_ip():
        ip = request.headers.get('X-Forwarded-For', request.remote_addr)
        logger.info(f"{api_name} Request from IP: {ip} to {request.path}")

    @app.get('/health')
    def health():
        return jsonify(status='ok')

    def graceful_close_server():
        """Cerrar Waitress sin duplicar la lógica interna de shutdown."""
        server = app.config.get('waitress_server')
        if server:
            try:
                logger.info("Cerrando servidor Waitress (close sockets)...")
                server.close()  # dejar de aceptar nuevas conexiones
                # Importante: NO llamar server.wait(); waitress.run coordina el shutdown
            except Exception as e:
                logger.error(f"Error al cerrar servidor: {e}")

    @app.post('/admin/shutdown')
    def admin_shutdown():
        token = request.headers.get('X-Admin-Token')
        expected = os.getenv('ADMIN_TOKEN')
        if expected and token != expected:
            return jsonify(error='Unauthorized'), 401
        # Programar cierre para después de responder
        def _shutdown():
            # pequeña espera para permitir que la respuesta salga
            time.sleep(0.2)
            graceful_close_server()
        threading.Thread(target=_shutdown, daemon=True).start()
        return jsonify(message='Shutdown scheduled'), 202

    def restart_process():
        """Cerrar sockets y re-ejecutar el proceso."""
        graceful_close_server()
        python = sys.executable
        args = [python] + sys.argv
        logger.info("Reiniciando proceso...")
        os.execv(python, args)

    @app.post('/admin/restart')
    def admin_restart():
        token = request.headers.get('X-Admin-Token')
        expected = os.getenv('ADMIN_TOKEN')
        if expected and token != expected:
            return jsonify(error='Unauthorized'), 401
        threading.Thread(target=restart_process, daemon=True).start()
        return jsonify(message='Restart scheduled'), 202


    # Registrar blueprint
    app.register_blueprint(ventas_bp, url_prefix="/api")
    app.register_blueprint(totalventas_bp, url_prefix="/api")
    app.register_blueprint(disponibilidad_bp, url_prefix="/api")
    app.register_blueprint(disponibilidadSN_bp, url_prefix="/api")
    app.register_blueprint(disponibilidadSP_bp, url_prefix="/api")
    app.register_blueprint(disponibilidadST_bp, url_prefix="/api")
    app.register_blueprint(categoriasprod_bp, url_prefix="/api")
    app.register_blueprint(seguirpedidos_bp, url_prefix="/api")
    app.register_blueprint(clientes_bp, url_prefix="/api")
    app.register_blueprint(masteritem_bp, url_prefix="/api")
    app.register_blueprint(itemprecio_bp, url_prefix="/api")
    app.register_blueprint(docsxfacturar_bp, url_prefix="/api")
    app.register_blueprint(tblventames_bp, url_prefix="/api")
    app.register_blueprint(dondestaMiPedido_bp, url_prefix="/api")
    app.register_blueprint(mcc_documento_bp, url_prefix="/api")
    app.register_blueprint(auth_bp, url_prefix="/api")

    # @app.before_request
    # def validar_acceso_interno():

        # if request.path == '/api/codesing':
        #     return None
            
        # token = request.headers.get('X-API-KEY')
        
        # try:
        #     # Validar token (puedes usar tu SECRET_KEY desde app.config)
        #     if not token or token != internal_api_key:
        #         logger.warning(f"Intento de acceso no autorizado desde IP: {request.remote_addr}")
        #         return jsonify({"error": "Acceso no autorizado: Token invalido o ausente"}), 401
            
        # except Exception as e:
        #     return jsonify({"error": "Acceso no autorizado: Token invalido o expirado"}), 401
            
        
    @app.route('/')

    # def index():
    #    return jsonify({"status": "API Activa"})

    def home():
        logger.info("Ruta '/' accedida")
        return 'API Ventas MCL'

    # Manejo de errores
    @app.errorhandler(500)
    def error_500(e):
        logger.exception("Error 500")
        return jsonify(error="Error interno del servidor"), 500

    @app.errorhandler(404)
    def error_404(e):
        logger.warning("Ruta no encontrada")
        return jsonify(error="Ruta no encontrada"), 404

    return app    

app = create_app()

if __name__ == '__main__':
    debug = os.getenv("APP_DEBUG", "False") == "True"
    port = int(os.getenv("APP_PORT", 5002))
    host = os.getenv('IP_SERVER') or '0.0.0.0'
    
    app.run(host=host, debug=debug, port=port)
    

    
    