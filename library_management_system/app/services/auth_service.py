"""Authentication Service"""
from app import db
from app.models.user import User
from datetime import datetime

class AuthService:
    """Service for authentication operations"""
    
    @staticmethod
    def login(username, password):
        """
        Login user and return user object if credentials are valid
        
        Args:
            username (str): Username
            password (str): Password
            
        Returns:
            User: User object if credentials are valid, None otherwise
        """
        if not username or not password:
            return None
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.is_active and user.check_password(password):
            # Update last login info
            return user
        
        return None
    
    @staticmethod
    def create_user(username, password, role='Librarian'):
        """
        Create new user (Admin only)
        
        Args:
            username (str): Username
            password (str): Password
            role (str): Role ('Admin' or 'Librarian')
            
        Returns:
            dict: {'success': bool, 'message': str, 'user': User or None}
        """
        # Check if username already exists
        if User.query.filter_by(username=username).first():
            return {'success': False, 'message': 'Username already exists', 'user': None}
        
        # Validate inputs
        if not username or len(username) < 3:
            return {'success': False, 'message': 'Username must be at least 3 characters', 'user': None}
        
        if not password or len(password) < 6:
            return {'success': False, 'message': 'Password must be at least 6 characters', 'user': None}
        
        if role not in ['Admin', 'Librarian']:
            return {'success': False, 'message': 'Invalid role', 'user': None}
        
        try:
            user = User(username=username, role=role)
            user.set_password(password)
            db.session.add(user)
            db.session.commit()
            return {'success': True, 'message': 'User created successfully', 'user': user}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': f'Error creating user: {str(e)}', 'user': None}
    
    @staticmethod
    def update_user(user_id, **kwargs):
        """
        Update user information
        
        Args:
            user_id (int): User ID
            **kwargs: Fields to update (username, role, is_active, password)
            
        Returns:
            dict: {'success': bool, 'message': str}
        """
        user = User.query.get(user_id)
        
        if not user:
            return {'success': False, 'message': 'User not found'}
        
        try:
            if 'username' in kwargs:
                # Check if new username already exists
                existing = User.query.filter_by(username=kwargs['username']).first()
                if existing and existing.user_id != user_id:
                    return {'success': False, 'message': 'Username already exists'}
                user.username = kwargs['username']
            
            if 'role' in kwargs and kwargs['role'] in ['Admin', 'Librarian']:
                user.role = kwargs['role']
            
            if 'is_active' in kwargs:
                user.is_active = kwargs['is_active']
            
            if 'password' in kwargs and kwargs['password']:
                user.set_password(kwargs['password'])
            
            db.session.commit()
            return {'success': True, 'message': 'User updated successfully'}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': f'Error updating user: {str(e)}'}
    
    @staticmethod
    def delete_user(user_id):
        """
        Delete user (soft delete or hard delete)
        
        Args:
            user_id (int): User ID
            
        Returns:
            dict: {'success': bool, 'message': str}
        """
        user = User.query.get(user_id)
        
        if not user:
            return {'success': False, 'message': 'User not found'}
        
        # Prevent deleting the last admin
        if user.is_admin():
            admin_count = User.query.filter_by(role='Admin', is_active=True).count()
            if admin_count == 1:
                return {'success': False, 'message': 'Cannot delete the last admin user'}
        
        try:
            # Soft delete
            user.is_active = False
            db.session.commit()
            return {'success': True, 'message': 'User deleted successfully'}
        except Exception as e:
            db.session.rollback()
            return {'success': False, 'message': f'Error deleting user: {str(e)}'}
    
    @staticmethod
    def get_user_by_id(user_id):
        """Get user by ID"""
        return User.query.get(user_id)
    
    @staticmethod
    def get_all_users(page=1, per_page=10, role=None, is_active=None):
        """
        Get all users with pagination
        
        Args:
            page (int): Page number
            per_page (int): Records per page
            role (str): Filter by role
            is_active (bool): Filter by active status
            
        Returns:
            dict: {'total': int, 'pages': int, 'current_page': int, 'users': list}
        """
        query = User.query
        
        if role:
            query = query.filter_by(role=role)
        
        if is_active is not None:
            query = query.filter_by(is_active=is_active)
        
        pagination = query.paginate(page=page, per_page=per_page)
        
        return {
            'total': pagination.total,
            'pages': pagination.pages,
            'current_page': page,
            'users': [user.to_dict() for user in pagination.items]
        }
