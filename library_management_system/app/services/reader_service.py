"""Reader Service"""
from app import db
from app.models.reader import Reader
from app.models.borrow_record import BorrowRecord
from datetime import datetime

class ReaderService:
    """Service for reader management"""
    
    @staticmethod
    def create_reader(ma_doc_gia, ho_ten, lop, ngay_sinh, gioi_tinh=None, sdt=None, email=None):
        """
        Create new reader
        
        Args:
            ma_doc_gia (str): Reader ID
            ho_ten (str): Full name
            lop (str): Class
            ngay_sinh (date): Date of birth
            gioi_tinh (str): Gender
            sdt (str): Phone
            email (str): Email
            
        Returns:
            dict: {'success': bool, 'message': str, 'reader': Reader or None}
        """
        # Check if reader already exists
        if Reader.query.get(ma_doc_gia):
            return {'success': False, 'message': 'Reader ID already exists', 'reader': None}
        
        # Validate inputs
        if not ho_ten or len(ho_ten.strip()) == 0:
            return {'success': False, 'message': 'Full name is required', 'reader': None}
        
        if not lop or len(lop.strip()) == 0:
            return {'success': False, 'message': 'Class is required', 'reader': None}
        
        try:
            reader = Reader(
                ma_doc_gia=ma_doc_gia,
                ho_ten=ho_ten,
                lop=lop,
                ngay_sinh=ngay_sinh,
                gioi_tinh=gioi_tinh,
                sdt=sdt,
                email=email
            )
            db.session.add(reader)
            db.session.commit()
            return {'success': True, 'message': 'Reader created successfully', 'reader': reader}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': f'Error creating reader: {str(e)}', 'reader': None}
    
    @staticmethod
    def update_reader(ma_doc_gia, **kwargs):
        """
        Update reader information
        
        Args:
            ma_doc_gia (str): Reader ID
            **kwargs: Fields to update
            
        Returns:
            dict: {'success': bool, 'message': str}
        """
        reader = Reader.query.get(ma_doc_gia)
        
        if not reader:
            return {'success': False, 'message': 'Reader not found'}
        
        try:
            allowed_fields = ['ho_ten', 'lop', 'ngay_sinh', 'gioi_tinh', 'sdt', 'email', 'is_active']
            
            for field, value in kwargs.items():
                if field in allowed_fields:
                    setattr(reader, field, value)
            
            db.session.commit()
            return {'success': True, 'message': 'Reader updated successfully'}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': f'Error updating reader: {str(e)}'}
    
    @staticmethod
    def delete_reader(ma_doc_gia):
        """
        Delete reader (check if has unreturned books)
        
        Args:
            ma_doc_gia (str): Reader ID
            
        Returns:
            dict: {'success': bool, 'message': str}
        """
        reader = Reader.query.get(ma_doc_gia)
        
        if not reader:
            return {'success': False, 'message': 'Reader not found'}
        
        # Check if reader has unreturned books
        unreturned = BorrowRecord.query.filter_by(
            ma_doc_gia=ma_doc_gia,
            tinh_trang='Borrowing'
        ).first()
        
        if unreturned:
            return {'success': False, 'message': 'Reader has unreturned books. Cannot delete.'}
        
        try:
            # Soft delete
            reader.is_active = False
            db.session.commit()
            return {'success': True, 'message': 'Reader deleted successfully'}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': f'Error deleting reader: {str(e)}'}
    
    @staticmethod
    def get_reader(ma_doc_gia):
        """Get reader by ID"""
        return Reader.query.get(ma_doc_gia)
    
    @staticmethod
    def get_all_readers(page=1, per_page=20, is_active=None, lop=None, gioi_tinh=None, search=None):
        """
        Get all readers with pagination and filters
        
        Args:
            page (int): Page number
            per_page (int): Records per page
            is_active (bool): Filter by active status
            lop (str): Filter by class
            gioi_tinh (str): Filter by gender
            search (str): Search by name or ID
            
        Returns:
            dict: {'total': int, 'pages': int, 'current_page': int, 'readers': list}
        """
        query = Reader.query
        
        if is_active is not None:
            query = query.filter_by(is_active=is_active)
        
        if lop:
            query = query.filter_by(lop=lop)
        
        if gioi_tinh:
            query = query.filter_by(gioi_tinh=gioi_tinh)
        
        if search:
            query = query.filter(
                db.or_(
                    Reader.ma_doc_gia.ilike(f'%{search}%'),
                    Reader.ho_ten.ilike(f'%{search}%')
                )
            )
        
        pagination = query.paginate(page=page, per_page=per_page)
        
        return {
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page,
            'readers': [reader.to_dict() for reader in pagination.items]
        }
