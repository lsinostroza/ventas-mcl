from flask import Blueprint, jsonify, request
from dotenv import load_dotenv
import os

load_dotenv()   

auth_bp = Blueprint("auth_bp", __name__)

@auth_bp.route("/codesing", methods=["GET"])
def authenticate():
    
    try:
        api_key = os.getenv("API_KEY")
        return jsonify(api_key), 200
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500