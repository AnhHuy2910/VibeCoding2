"""Helper functions"""
from datetime import datetime
from flask import session
from app.models.user import User

def get_current_user():
    """Get current logged-in user"""
    if 'user_id' in session:
        return User.query.get(session['user_id'])
    return None

def is_user_admin():
    """Check if current user is admin"""
    user = get_current_user()
    return user and user.is_admin()

def is_user_librarian():
    """Check if current user is librarian"""
    user = get_current_user()
    return user and user.is_librarian()

def flash_message(message, category='info'):
    """Helper to create flash message"""
    return {'message': message, 'category': category}

def paginate_results(query, page=1, per_page=20):
    """Helper to paginate query results"""
    pagination = query.paginate(page=page, per_page=per_page)
    return {
        'total': pagination.total,
        'pages': pagination.pages,
        'current_page': page,
        'items': pagination.items,
        'has_prev': pagination.has_prev,
        'has_next': pagination.has_next
    }

def format_date(date_obj):
    """Format date to Vietnamese format"""
    if not date_obj:
        return None
    if isinstance(date_obj, str):
        try:
            date_obj = datetime.strptime(date_obj, '%Y-%m-%d').date()
        except:
            return date_obj
    return date_obj.strftime('%d/%m/%Y')

def format_datetime(datetime_obj):
    """Format datetime to Vietnamese format"""
    if not datetime_obj:
        return None
    if isinstance(datetime_obj, str):
        try:
            datetime_obj = datetime.strptime(datetime_obj, '%Y-%m-%d %H:%M:%S')
        except:
            return datetime_obj
    return datetime_obj.strftime('%d/%m/%Y %H:%M:%S')
