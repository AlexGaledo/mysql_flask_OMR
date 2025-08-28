from flask import Flask, jsonify
from flask_cors import CORS
from app.config import Config
from .routes import register_routes
from .extensions import db, migrate

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)  
    
    CORS(app)

    db.init_app(app)              
    migrate.init_app(app, db)     

    #import alembic
    from .database import models  

    @app.route('/')
    def home():
        return jsonify({"response": "orm-powered backend"}), 200

    register_routes(app)

    return app
