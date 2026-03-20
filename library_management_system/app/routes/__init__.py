"""Routes initialization"""
from .auth import auth_bp
from .admin import admin_bp
from .librarian import librarian_bp

__all__ = ['auth_bp', 'admin_bp', 'librarian_bp']
