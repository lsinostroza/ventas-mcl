from flask import Flask, app, jsonify, g
from flask_cors import CORS
from dotenv import load_dotenv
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

# from routes.numeroslpn_route import numeroslpn_bp
from utils.logger import configurar_logger
import os
import jwt  
import datetime
from functools import lru_cache
from collections import OrderedDict

# Cargar variables de entorno
load_dotenv()


MAX_CACHE_SIZE = 1000  # Tamaño máximo del caché

#configuration
JWT_SECRET = os.getenv("JWT_SECRET")
JWT_EXPIRATION_MINUTES = int(os.getenv("JWT_EXPIRATION_MINUTES",15))   

cache_tokens = OrderedDict()


def token_valido(token):

    if token.startswith("Bearer "):
        token = token.split(" ")[1]  # Extraer el token después de "Bearer "


    if token in cache_tokens:
        cache_tokens.move_to_end(token)  # Mover el token al final para marcarlo como recientemente usado
        return True

    try:
        jwt.decode(token, JWT_SECRET, algorithms=["HS256"])
        cache_tokens[token] = True
        cache_tokens.move_to_end(token)  # Mover el token al final para marcarlo como recientemente usado

        if len(cache_tokens) > MAX_CACHE_SIZE:
            cache_tokens.popitem(last=False)  # Eliminar el token menos recientemente usado
        return True
    
    except jwt.ExpiredSignatureError:
        return False
    except jwt.InvalidTokenError:
        return False



def create_app ():

    app = Flask(__name__)
    logger = configurar_logger()
    CORS(app) 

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


    @app.before_request
    def verificar_token():
        if app.debug:
            return  # No verificar token en modo debug

        if request.path.startswith('/api'):
            token = request.headers.get('Authorization')
            
            if not token or not token_valido(token):
                logger.warning(f"Acceso denegado: {request.remote_addr}")
                return jsonify({"error": "Token inválido o ausente"}), 401


    @app.route('/')

    #def index():
    #    return jsonify({"status": "API Activa"})

    def home():
        logger.info("Ruta '/' accedida")
        return 'API Ventas PY MCL SAPB1'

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

if __name__ == '__main__':
    debug = os.getenv("APP_DEBUG", "False") == "True"
    port = int(os.getenv("APP_PORT", 5002))
        
    app.run(host=os.getenv("IP_SERVER"), debug=debug, port=port)
    
    