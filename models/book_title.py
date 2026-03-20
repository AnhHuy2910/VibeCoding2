from app import db
from datetime import datetime

class BookTitle(db.Model):
    """Book Title model (Đầu sách)"""
    __tablename__ = 'book_titles'
    
    ma_dau_sach = db.Column(db.String(20), primary_key=True)
    ten_dau_sach = db.Column(db.String(200), nullable=False, index=True)
    nha_xuat_ban = db.Column(db.String(100), nullable=True)
    so_trang = db.Column(db.Integer, nullable=True)
    kich_thuoc = db.Column(db.String(50), nullable=True)  # e.g., "15x21 cm"
    tac_gia = db.Column(db.String(100), nullable=True)
    so_luong_sach = db.Column(db.Integer, default=0)
    ma_chuyen_nganh = db.Column(db.String(20), db.ForeignKey('specialties.ma_chuyen_nganh'), nullable=False)
    mo_ta = db.Column(db.Text, nullable=True)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    book_copies = db.relationship('BookCopy', backref='title', lazy='dynamic', cascade='all, delete-orphan')
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'ma_dau_sach': self.ma_dau_sach,
            'ten_dau_sach': self.ten_dau_sach,
            'nha_xuat_ban': self.nha_xuat_ban,
            'so_trang': self.so_trang,
            'kich_thuoc': self.kich_thuoc,
            'tac_gia': self.tac_gia,
            'so_luong_sach': self.so_luong_sach,
            'ma_chuyen_nganh': self.ma_chuyen_nganh,
            'mo_ta': self.mo_ta,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def __repr__(self):
        return f'<BookTitle {self.ma_dau_sach}: {self.ten_dau_sach}>'
