from app import db
from datetime import datetime

class BookCopy(db.Model):
    """Book Copy model (Bản sao sách)"""
    __tablename__ = 'book_copies'
    
    ma_sach = db.Column(db.String(20), primary_key=True)
    ma_dau_sach = db.Column(db.String(20), db.ForeignKey('book_titles.ma_dau_sach'), nullable=False, index=True)
    tinh_trang = db.Column(db.String(30), default='Available')  # Available, Borrowed, Damaged, Lost, InMaintenance
    ngay_nhap = db.Column(db.Date, nullable=False)
    ghi_chu = db.Column(db.Text, nullable=True)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    borrow_records = db.relationship('BorrowRecord', backref='book_copy', lazy='dynamic', cascade='all, delete-orphan')
    
    def is_available(self):
        """Check if book copy is available"""
        return self.tinh_trang == 'Available' and self.is_active
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'ma_sach': self.ma_sach,
            'ma_dau_sach': self.ma_dau_sach,
            'tinh_trang': self.tinh_trang,
            'ngay_nhap': self.ngay_nhap.isoformat() if self.ngay_nhap else None,
            'ghi_chu': self.ghi_chu,
            'is_active': self.is_active,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def __repr__(self):
        return f'<BookCopy {self.ma_sach}>'
