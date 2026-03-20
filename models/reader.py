from app import db
from datetime import datetime

class Reader(db.Model):
    """Reader model (Student/Library Member)"""
    __tablename__ = 'readers'
    
    ma_doc_gia = db.Column(db.String(20), primary_key=True)
    ho_ten = db.Column(db.String(100), nullable=False, index=True)
    lop = db.Column(db.String(50), nullable=False)
    ngay_sinh = db.Column(db.Date, nullable=False)
    gioi_tinh = db.Column(db.String(10), nullable=True)  # Nam, Nữ
    sdt = db.Column(db.String(15), nullable=True)
    email = db.Column(db.String(100), unique=True, nullable=True)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    borrow_records = db.relationship('BorrowRecord', backref='reader', lazy='dynamic', cascade='all, delete-orphan')
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'ma_doc_gia': self.ma_doc_gia,
            'ho_ten': self.ho_ten,
            'lop': self.lop,
            'ngay_sinh': self.ngay_sinh.isoformat() if self.ngay_sinh else None,
            'gioi_tinh': self.gioi_tinh,
            'sdt': self.sdt,
            'email': self.email,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def __repr__(self):
        return f'<Reader {self.ma_doc_gia}: {self.ho_ten}>'
