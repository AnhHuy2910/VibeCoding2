from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os
from config import config

db = SQLAlchemy()

def create_app(config_name=None):
    """Application factory"""
    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'development')
    
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Initialize extensions
    db.init_app(app)
    
    # Register blueprints
    from app.routes import auth_bp, admin_bp, librarian_bp
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(librarian_bp)
    
    # Create tables
    with app.app_context():
        db.create_all()
    
    # Register context processors
    register_context_processors(app)
    
    return app

def register_context_processors(app):
    """Register template context processors"""
    @app.context_processor
    def inject_user():
        from flask import session
        user = None
        if 'user_id' in session:
            from app.models.user import User
            user = User.query.get(session['user_id'])
        return dict(current_user=user)
