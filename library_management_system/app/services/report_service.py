"""Report Service"""
from app import db
from app.models.borrow_record import BorrowRecord
from app.models.book_copy import BookCopy
from app.models.book_title import BookTitle
from app.models.reader import Reader
from sqlalchemy import func, desc

class ReportService:
    """Service for generating reports"""
    
    @staticmethod
    def get_most_borrowed_books(limit=10):
        """
        Get most borrowed books
        
        Returns:
            list: List of dicts with book info and borrow count
        """
        results = db.session.query(
            BookTitle.ma_dau_sach,
            BookTitle.ten_dau_sach,
            BookTitle.tac_gia,
            func.count(BorrowRecord.ma_phieu_muon).label('borrow_count')
        ).join(
            BookCopy, BookTitle.ma_dau_sach == BookCopy.ma_dau_sach
        ).join(
            BorrowRecord, BookCopy.ma_sach == BorrowRecord.ma_sach
        ).group_by(
            BookTitle.ma_dau_sach
        ).order_by(
            desc('borrow_count')
        ).limit(limit).all()
        
        return [
            {
                'ma_dau_sach': r[0],
                'ten_dau_sach': r[1],
                'tac_gia': r[2],
                'so_lan_muon': r[3]
            }
            for r in results
        ]
    
    @staticmethod
    def get_unreturned_books_report():
        """
        Get report of unreturned books
        
        Returns:
            list: List of dicts with unreturned book info
        """
        results = db.session.query(
            BorrowRecord.ma_phieu_muon,
            Reader.ma_doc_gia,
            Reader.ho_ten,
            BookTitle.ma_dau_sach,
            BookTitle.ten_dau_sach,
            BorrowRecord.ngay_muon,
            BorrowRecord.ngay_tra_du_kien
        ).join(
            Reader, BorrowRecord.ma_doc_gia == Reader.ma_doc_gia
        ).join(
            BookCopy, BorrowRecord.ma_sach == BookCopy.ma_sach
        ).join(
            BookTitle, BookCopy.ma_dau_sach == BookTitle.ma_dau_sach
        ).filter(
            BorrowRecord.tinh_trang == 'Borrowing'
        ).all()
        
        return [
            {
                'ma_phieu_muon': r[0],
                'ma_doc_gia': r[1],
                'ho_ten': r[2],
                'ma_dau_sach': r[3],
                'ten_dau_sach': r[4],
                'ngay_muon': r[5],
                'ngay_tra_du_kien': r[6]
            }
            for r in results
        ]
    
    @staticmethod
    def get_reader_borrow_history(ma_doc_gia):
        """Get borrow history of a reader"""
        results = BorrowRecord.query.filter_by(ma_doc_gia=ma_doc_gia).all()
        return [r.to_dict() for r in results]
    
    @staticmethod
    def get_library_statistics():
        """Get overall library statistics"""
        from app.models.user import User
        
        total_users = User.query.filter_by(is_active=True).count()
        total_readers = Reader.query.filter_by(is_active=True).count()
        total_books = BookTitle.query.filter_by(is_active=True).count()
        total_copies = BookCopy.query.filter_by(is_active=True).count()
        borrowed_copies = BookCopy.query.filter_by(tinh_trang='Borrowed').count()
        available_copies = BookCopy.query.filter_by(tinh_trang='Available').count()
        total_borrows = BorrowRecord.query.count()
        unreturned = BorrowRecord.query.filter_by(tinh_trang='Borrowing').count()
        
        return {
            'total_users': total_users,
            'total_readers': total_readers,
            'total_books': total_books,
            'total_copies': total_copies,
            'borrowed_copies': borrowed_copies,
            'available_copies': available_copies,
            'total_borrows': total_borrows,
            'unreturned': unreturned
        }
