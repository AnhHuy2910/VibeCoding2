"""Borrowing Service"""
from app import db
from app.models.borrow_record import BorrowRecord
from app.models.book_copy import BookCopy
from app.models.book_title import BookTitle
from app.models.reader import Reader
from datetime import datetime
from config import Config

class BorrowService:
    """Service for borrowing management"""
    
    @staticmethod
    def create_borrow_record(ma_sach, ma_doc_gia, user_id, ngay_tra_du_kien=None, ghi_chu=None):
        """
        Create new borrow record
        
        Args:
            ma_sach (str): Book copy ID
            ma_doc_gia (str): Reader ID
            user_id (int): Librarian user ID
            ngay_tra_du_kien (date): Expected return date
            ghi_chu (str): Notes
            
        Returns:
            dict: {'success': bool, 'message': str, 'record': BorrowRecord or None}
        """
        # Validate reader exists
        reader = Reader.query.get(ma_doc_gia)
        if not reader or not reader.is_active:
            return {'success': False, 'message': 'Reader not found or not active', 'record': None}
        
        # Validate book copy exists
        book_copy = BookCopy.query.get(ma_sach)
        if not book_copy or not book_copy.is_active:
            return {'success': False, 'message': 'Book copy not found or not active', 'record': None}
        
        # Check if book is available
        if not book_copy.is_available():
            return {'success': False, 'message': 'Book copy is not available', 'record': None}
        
        # Check if reader has unreturned books
        unreturned = BorrowRecord.query.filter_by(
            ma_doc_gia=ma_doc_gia,
            tinh_trang='Borrowing'
        ).count()
        
        if unreturned >= Config.MAX_BORROW_COUNT:
            return {'success': False, 'message': f'Reader has reached maximum borrow limit ({Config.MAX_BORROW_COUNT})', 'record': None}
        
        try:
            # Begin transaction
            borrow_record = BorrowRecord(
                ma_sach=ma_sach,
                ma_doc_gia=ma_doc_gia,
                user_id=user_id,
                ngay_muon=datetime.utcnow().date(),
                ngay_tra_du_kien=ngay_tra_du_kien,
                tinh_trang='Borrowing',
                ghi_chu=ghi_chu
            )
            
            # Update book copy status
            book_copy.tinh_trang = 'Borrowed'
            
            # Decrease book title quantity if it tracks available count
            # (Optional: if you want to track only available books)
            
            db.session.add(borrow_record)
            db.session.commit()
            
            return {'success': True, 'message': 'Borrow record created successfully', 'record': borrow_record}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': f'Error creating borrow record: {str(e)}', 'record': None}
    
    @staticmethod
    def get_borrow_record(ma_phieu_muon):
        """Get borrow record by ID"""
        return BorrowRecord.query.get(ma_phieu_muon)
    
    @staticmethod
    def get_reader_current_borrow(ma_doc_gia):
        """Get current active borrow record for reader"""
        return BorrowRecord.query.filter_by(
            ma_doc_gia=ma_doc_gia,
            tinh_trang='Borrowing'
        ).first()
    
    @staticmethod
    def get_all_borrow_records(page=1, per_page=20, ma_doc_gia=None, tinh_trang=None):
        """Get all borrow records with pagination"""
        query = BorrowRecord.query
        
        if ma_doc_gia:
            query = query.filter_by(ma_doc_gia=ma_doc_gia)
        
        if tinh_trang:
            query = query.filter_by(tinh_trang=tinh_trang)
        
        pagination = query.paginate(page=page, per_page=per_page)
        
        return {
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page,
            'records': [r.to_dict() for r in pagination.items]
        }
    
    @staticmethod
    def get_unreturned_books():
        """Get all unreturned books"""
        return BorrowRecord.query.filter_by(tinh_trang='Borrowing').all()


class ReturnService:
    """Service for book return"""
    
    @staticmethod
    def return_book(ma_phieu_muon, tinh_trang_sach='Available', ghi_chu=None):
        """
        Process book return
        
        Args:
            ma_phieu_muon (int): Borrow record ID
            tinh_trang_sach (str): Book status after return (Available, Damaged, Lost)
            ghi_chu (str): Notes
            
        Returns:
            dict: {'success': bool, 'message': str}
        """
        borrow_record = BorrowRecord.query.get(ma_phieu_muon)
        
        if not borrow_record:
            return {'success': False, 'message': 'Borrow record not found'}
        
        if borrow_record.tinh_trang != 'Borrowing':
            return {'success': False, 'message': 'Book has already been returned'}
        
        valid_status = ['Available', 'Damaged', 'Lost']
        if tinh_trang_sach not in valid_status:
            return {'success': False, 'message': f'Invalid status. Must be one of: {", ".join(valid_status)}'}
        
        try:
            # Begin transaction
            # Update borrow record
            borrow_record.ngay_tra = datetime.utcnow().date()
            borrow_record.tinh_trang = 'Returned'
            
            # Update book copy status
            book_copy = BookCopy.query.get(borrow_record.ma_sach)
            if book_copy:
                book_copy.tinh_trang = tinh_trang_sach
                if ghi_chu:
                    book_copy.ghi_chu = ghi_chu
            
            # Update book title quantity if needed
            # (only count available copies)
            
            db.session.commit()
            return {'success': True, 'message': 'Book returned successfully'}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': f'Error returning book: {str(e)}'}
