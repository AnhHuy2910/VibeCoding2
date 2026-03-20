"""Authentication Routes"""
from flask import Blueprint, render_template, request, session, redirect, url_for, flash, jsonify
from app.services.auth_service import AuthService
from app.utils.decorators import login_required

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/', methods=['GET'])
@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    """Login page and authentication"""
    if request.method == 'GET':
        # If already logged in, redirect to dashboard
        if 'user_id' in session:
            from app.models.user import User
            user = User.query.get(session['user_id'])
            if user:
                if user.is_admin():
                    return redirect(url_for('admin.dashboard'))
                else:
                    return redirect(url_for('librarian.dashboard'))
        
        return render_template('auth/login.html')
    
    # Handle POST request (login form submission)
    username = request.form.get('username', '').strip()
    password = request.form.get('password', '')
    
    if not username or not password:
        flash('Username and password are required', 'error')
        return render_template('auth/login.html')
    
    # Authenticate user
    user = AuthService.login(username, password)
    
    if user:
        # Set session
        session['user_id'] = user.user_id
        session['username'] = user.username
        session['role'] = user.role
        session.permanent = True
        
        # Redirect based on role
        if user.is_admin():
            flash(f'Welcome, Admin {user.username}!', 'success')
            return redirect(url_for('admin.dashboard'))
        else:
            flash(f'Welcome, {user.username}!', 'success')
            return redirect(url_for('librarian.dashboard'))
    else:
        flash('Invalid username or password', 'error')
        return render_template('auth/login.html', username=username)


@auth_bp.route('/logout', methods=['POST', 'GET'])
@login_required
def logout():
    """Logout user"""
    session.clear()
    flash('You have been logged out successfully', 'success')
    return redirect(url_for('auth.login'))
