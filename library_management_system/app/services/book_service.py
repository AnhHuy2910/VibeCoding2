"""Book Service and Specialty Service"""
from app import db
from app.models.specialty import Specialty
from app.models.book_title import BookTitle
from app.models.book_copy import BookCopy
from datetime import datetime

class SpecialtyService:
    """Service for specialty management"""
    
    @staticmethod
    def create_specialty(ma_chuyen_nganh, ten_chuyen_nganh, mo_ta=None):
        """Create new specialty"""
        if Specialty.query.get(ma_chuyen_nganh):
            return {'success': False, 'message': 'Specialty ID already exists', 'specialty': None}
        
        if Specialty.query.filter_by(ten_chuyen_nganh=ten_chuyen_nganh).first():
            return {'success': False, 'message': 'Specialty name already exists', 'specialty': None}
        
        try:
            specialty = Specialty(
                ma_chuyen_nganh=ma_chuyen_nganh,
                ten_chuyen_nganh=ten_chuyen_nganh,
                mo_ta=mo_ta
            )
            db.session.add(specialty)
            db.session.commit()
            return {'success': True, 'message': 'Specialty created successfully', 'specialty': specialty}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': f'Error creating specialty: {str(e)}', 'specialty': None}
    
    @staticmethod
    def update_specialty(ma_chuyen_nganh, **kwargs):
        """Update specialty"""
        specialty = Specialty.query.get(ma_chuyen_nganh)
        
        if not specialty:
            return {'success': False, 'message': 'Specialty not found'}
        
        try:
            if 'ten_chuyen_nganh' in kwargs:
                specialty.ten_chuyen_nganh = kwargs['ten_chuyen_nganh']
            
            if 'mo_ta' in kwargs:
                specialty.mo_ta = kwargs['mo_ta']
            
            if 'is_active' in kwargs:
                specialty.is_active = kwargs['is_active']
            
            db.session.commit()
            return {'success': True, 'message': 'Specialty updated successfully'}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': f'Error updating specialty: {str(e)}'}
    
    @staticmethod
    def delete_specialty(ma_chuyen_nganh):
        """Delete specialty"""
        specialty = Specialty.query.get(ma_chuyen_nganh)
        
        if not specialty:
            return {'success': False, 'message': 'Specialty not found'}
        
        try:
            specialty.is_active = False
            db.session.commit()
            return {'success': True, 'message': 'Specialty deleted successfully'}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': f'Error deleting specialty: {str(e)}'}
    
    @staticmethod
    def get_specialty(ma_chuyen_nganh):
        """Get specialty by ID"""
        return Specialty.query.get(ma_chuyen_nganh)
    
    @staticmethod
    def get_all_specialties(page=1, per_page=20, is_active=True):
        """Get all specialties with pagination"""
        query = Specialty.query.filter_by(is_active=is_active)
        pagination = query.paginate(page=page, per_page=per_page)
        
        return {
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page,
            'specialties': [s.to_dict() for s in pagination.items]
        }


class BookTitleService:
    """Service for book title management"""
    
    @staticmethod
    def create_book_title(ma_dau_sach, ten_dau_sach, ma_chuyen_nganh, **kwargs):
        """Create new book title"""
        if BookTitle.query.get(ma_dau_sach):
            return {'success': False, 'message': 'Book title ID already exists', 'book_title': None}
        
        # Check if specialty exists
        if not Specialty.query.get(ma_chuyen_nganh):
            return {'success': False, 'message': 'Specialty not found', 'book_title': None}
        
        try:
            book_title = BookTitle(
                ma_dau_sach=ma_dau_sach,
                ten_dau_sach=ten_dau_sach,
                ma_chuyen_nganh=ma_chuyen_nganh,
                nha_xuat_ban=kwargs.get('nha_xuat_ban'),
                so_trang=kwargs.get('so_trang'),
                kich_thuoc=kwargs.get('kich_thuoc'),
                tac_gia=kwargs.get('tac_gia'),
                so_luong_sach=kwargs.get('so_luong_sach', 0),
                mo_ta=kwargs.get('mo_ta')
            )
            db.session.add(book_title)
            db.session.commit()
            return {'success': True, 'message': 'Book title created successfully', 'book_title': book_title}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': f'Error creating book title: {str(e)}', 'book_title': None}
    
    @staticmethod
    def update_book_title(ma_dau_sach, **kwargs):
        """Update book title"""
        book_title = BookTitle.query.get(ma_dau_sach)
        
        if not book_title:
            return {'success': False, 'message': 'Book title not found'}
        
        try:
            allowed_fields = ['ten_dau_sach', 'nha_xuat_ban', 'so_trang', 'kich_thuoc', 'tac_gia', 'mo_ta', 'is_active']
            
            for field, value in kwargs.items():
                if field in allowed_fields:
                    setattr(book_title, field, value)
            
            db.session.commit()
            return {'success': True, 'message': 'Book title updated successfully'}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': f'Error updating book title: {str(e)}'}
    
    @staticmethod
    def delete_book_title(ma_dau_sach):
        """Delete book title"""
        book_title = BookTitle.query.get(ma_dau_sach)
        
        if not book_title:
            return {'success': False, 'message': 'Book title not found'}
        
        try:
            book_title.is_active = False
            db.session.commit()
            return {'success': True, 'message': 'Book title deleted successfully'}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': f'Error deleting book title: {str(e)}'}
    
    @staticmethod
    def get_book_title(ma_dau_sach):
        """Get book title by ID"""
        return BookTitle.query.get(ma_dau_sach)
    
    @staticmethod
    def get_all_book_titles(page=1, per_page=20, ma_chuyen_nganh=None, search=None):
        """Get all book titles with pagination"""
        query = BookTitle.query.filter_by(is_active=True)
        
        if ma_chuyen_nganh:
            query = query.filter_by(ma_chuyen_nganh=ma_chuyen_nganh)
        
        if search:
            query = query.filter(
                db.or_(
                    BookTitle.ma_dau_sach.ilike(f'%{search}%'),
                    BookTitle.ten_dau_sach.ilike(f'%{search}%'),
                    BookTitle.tac_gia.ilike(f'%{search}%')
                )
            )
        
        pagination = query.paginate(page=page, per_page=per_page)
        
        return {
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page,
            'book_titles': [bt.to_dict() for bt in pagination.items]
        }


class BookCopyService:
    """Service for book copy management"""
    
    @staticmethod
    def create_book_copy(ma_sach, ma_dau_sach, ngay_nhap, tinh_trang='Available', ghi_chu=None):
        """Create new book copy"""
        if BookCopy.query.get(ma_sach):
            return {'success': False, 'message': 'Book copy ID already exists', 'book_copy': None}
        
        # Check if book title exists
        book_title = BookTitle.query.get(ma_dau_sach)
        if not book_title:
            return {'success': False, 'message': 'Book title not found', 'book_copy': None}
        
        try:
            book_copy = BookCopy(
                ma_sach=ma_sach,
                ma_dau_sach=ma_dau_sach,
                ngay_nhap=ngay_nhap,
                tinh_trang=tinh_trang,
                ghi_chu=ghi_chu
            )
            
            # Update book title quantity
            book_title.so_luong_sach = (book_title.so_luong_sach or 0) + 1
            
            db.session.add(book_copy)
            db.session.commit()
            return {'success': True, 'message': 'Book copy created successfully', 'book_copy': book_copy}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': f'Error creating book copy: {str(e)}', 'book_copy': None}
    
    @staticmethod
    def update_book_copy_status(ma_sach, tinh_trang, ghi_chu=None):
        """Update book copy status"""
        book_copy = BookCopy.query.get(ma_sach)
        
        if not book_copy:
            return {'success': False, 'message': 'Book copy not found'}
        
        valid_status = ['Available', 'Borrowed', 'Damaged', 'Lost', 'InMaintenance']
        if tinh_trang not in valid_status:
            return {'success': False, 'message': f'Invalid status. Must be one of: {", ".join(valid_status)}'}
        
        try:
            book_copy.tinh_trang = tinh_trang
            if ghi_chu:
                book_copy.ghi_chu = ghi_chu
            db.session.commit()
            return {'success': True, 'message': 'Book copy status updated successfully'}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': f'Error updating book copy: {str(e)}'}
    
    @staticmethod
    def delete_book_copy(ma_sach):
        """Delete book copy"""
        book_copy = BookCopy.query.get(ma_sach)
        
        if not book_copy:
            return {'success': False, 'message': 'Book copy not found'}
        
        try:
            book_title = BookTitle.query.get(book_copy.ma_dau_sach)
            if book_title:
                book_title.so_luong_sach = max(0, (book_title.so_luong_sach or 1) - 1)
            
            book_copy.is_active = False
            db.session.commit()
            return {'success': True, 'message': 'Book copy deleted successfully'}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': f'Error deleting book copy: {str(e)}'}
    
    @staticmethod
    def update_book_copy(ma_sach, **kwargs):
        """Update book copy information"""
        book_copy = BookCopy.query.get(ma_sach)
        
        if not book_copy:
            return {'success': False, 'message': 'Book copy not found'}
        
        try:
            allowed_fields = ['ma_dau_sach', 'ngay_nhap', 'tinh_trang', 'ghi_chu', 'is_active']
            
            for field, value in kwargs.items():
                if field in allowed_fields:
                    setattr(book_copy, field, value)
            
            db.session.commit()
            return {'success': True, 'message': 'Book copy updated successfully'}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': f'Error updating book copy: {str(e)}'}
    
    @staticmethod
    def get_book_copy(ma_sach):
        """Get book copy by ID"""
        return BookCopy.query.get(ma_sach)
    
    @staticmethod
    def get_all_book_copies(page=1, per_page=20, ma_dau_sach=None, tinh_trang=None):
        """Get all book copies with pagination"""
        query = BookCopy.query.filter_by(is_active=True)
        
        if ma_dau_sach:
            query = query.filter_by(ma_dau_sach=ma_dau_sach)
        
        if tinh_trang:
            query = query.filter_by(tinh_trang=tinh_trang)
        
        pagination = query.paginate(page=page, per_page=per_page)
        
        return {
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page,
            'book_copies': [bc.to_dict() for bc in pagination.items]
        }
