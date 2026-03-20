"""Main Flask Application"""
import os
from app import create_app, db
from app.models import User, Reader, Specialty, BookTitle, BookCopy, BorrowRecord

CONFIG_NAME = os.environ.get('FLASK_ENV', 'development')

app = create_app(CONFIG_NAME)

@app.shell_context_processor
def make_shell_context():
    """Make models available in shell"""
    return {
        'db': db,
        'User': User,
        'Reader': Reader,
        'Specialty': Specialty,
        'BookTitle': BookTitle,
        'BookCopy': BookCopy,
        'BorrowRecord': BorrowRecord
    }

@app.template_filter('datefmt')
def datefmt(date):
    """Format date in Vietnamese format"""
    if date is None:
        return ''
    # Handle both datetime objects and string dates
    from datetime import datetime
    if isinstance(date, str):
        # If it's a string, try to parse it
        try:
            date = datetime.strptime(date, '%Y-%m-%d').date()
        except:
            return date
    return date.strftime('%d/%m/%Y')

@app.errorhandler(404)
def not_found_error(error):
    """404 error handler"""
    return 'Page not found', 404

@app.errorhandler(403)
def forbidden_error(error):
    """403 error handler"""
    return 'You do not have permission to access this page', 403

@app.errorhandler(500)
def internal_error(error):
    """500 error handler"""
    db.session.rollback()
    return 'An internal error occurred', 500

if __name__ == '__main__':
    app.run(debug=os.environ.get('FLASK_DEBUG', True), port=5000)
