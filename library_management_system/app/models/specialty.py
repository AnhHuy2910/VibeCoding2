from app import db
from datetime import datetime

class Specialty(db.Model):
    """Specialty model (Chuyên ngành)"""
    __tablename__ = 'specialties'
    
    ma_chuyen_nganh = db.Column(db.String(20), primary_key=True)
    ten_chuyen_nganh = db.Column(db.String(100), nullable=False, unique=True, index=True)
    mo_ta = db.Column(db.Text, nullable=True)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    book_titles = db.relationship('BookTitle', backref='specialty', lazy='dynamic', cascade='all, delete-orphan')
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'ma_chuyen_nganh': self.ma_chuyen_nganh,
            'ten_chuyen_nganh': self.ten_chuyen_nganh,
            'mo_ta': self.mo_ta,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def __repr__(self):
        return f'<Specialty {self.ma_chuyen_nganh}>'
