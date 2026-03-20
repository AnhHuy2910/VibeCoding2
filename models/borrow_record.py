from app import db
from datetime import datetime

class BorrowRecord(db.Model):
    """Borrow Record model (Phiếu mượn)"""
    __tablename__ = 'borrow_records'
    
    ma_phieu_muon = db.Column(db.Integer, primary_key=True, autoincrement=True)
    ma_sach = db.Column(db.String(20), db.ForeignKey('book_copies.ma_sach'), nullable=False, index=True)
    ma_doc_gia = db.Column(db.String(20), db.ForeignKey('readers.ma_doc_gia'), nullable=False, index=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=False)  # Librarian who created this record
    ngay_muon = db.Column(db.Date, nullable=False, default=datetime.utcnow)
    ngay_tra_du_kien = db.Column(db.Date, nullable=True)
    ngay_tra = db.Column(db.Date, nullable=True, index=True)  # NULL if not returned yet
    tinh_trang = db.Column(db.String(20), default='Borrowing')  # Borrowing, Returned
    ghi_chu = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def is_active(self):
        """Check if borrow record is still active (not returned)"""
        return self.tinh_trang == 'Borrowing'
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'ma_phieu_muon': self.ma_phieu_muon,
            'ma_sach': self.ma_sach,
            'ma_doc_gia': self.ma_doc_gia,
            'user_id': self.user_id,
            'ngay_muon': self.ngay_muon.isoformat() if self.ngay_muon else None,
            'ngay_tra_du_kien': self.ngay_tra_du_kien.isoformat() if self.ngay_tra_du_kien else None,
            'ngay_tra': self.ngay_tra.isoformat() if self.ngay_tra else None,
            'tinh_trang': self.tinh_trang,
            'ghi_chu': self.ghi_chu,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def __repr__(self):
        return f'<BorrowRecord {self.ma_phieu_muon}>'
