"""Admin Routes"""
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from app.utils.decorators import admin_required
from app.services.auth_service import AuthService
from app.services.report_service import ReportService

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/dashboard', methods=['GET'])
@admin_required
def dashboard():
    """Admin dashboard"""
    stats = ReportService.get_library_statistics()
    return render_template('admin/dashboard.html', stats=stats)


@admin_bp.route('/users', methods=['GET'])
@admin_required
def list_users():
    """List all users"""
    page = request.args.get('page', 1, type=int)
    role = request.args.get('role', None)
    is_active_str = request.args.get('is_active', None)
    is_active = None if is_active_str is None else is_active_str == 'true'
    
    result = AuthService.get_all_users(page=page, per_page=10, role=role, is_active=is_active)
    
    return render_template('admin/users.html', 
                          users=result['users'],
                          total=result['total'],
                          pages=result['pages'],
                          current_page=result['current_page'])


@admin_bp.route('/users/add', methods=['GET', 'POST'])
@admin_required
def add_user():
    """Add new user"""
    if request.method == 'GET':
        return render_template('admin/add_user.html')
    
    username = request.form.get('username')
    password = request.form.get('password')
    role = request.form.get('role', 'Librarian')
    
    result = AuthService.create_user(username, password, role)
    
    if result['success']:
        flash('User created successfully', 'success')
        return redirect(url_for('admin.list_users'))
    else:
        flash(result['message'], 'error')
        return render_template('admin/add_user.html', username=username, role=role)


@admin_bp.route('/users/<int:user_id>/edit', methods=['GET', 'POST'])
@admin_required
def edit_user(user_id):
    """Edit user"""
    user = AuthService.get_user_by_id(user_id)
    
    if not user:
        flash('User not found', 'error')
        return redirect(url_for('admin.list_users'))
    
    if request.method == 'GET':
        return render_template('admin/edit_user.html', user=user)
    
    username = request.form.get('username')
    password = request.form.get('password')
    role = request.form.get('role')
    is_active = request.form.get('is_active') == 'on'
    
    update_data = {
        'username': username,
        'is_active': is_active
    }
    
    if role:
        update_data['role'] = role
    
    if password:
        update_data['password'] = password
    
    result = AuthService.update_user(user_id, **update_data)
    
    if result['success']:
        flash('User updated successfully', 'success')
        return redirect(url_for('admin.list_users'))
    else:
        flash(result['message'], 'error')
        return render_template('admin/edit_user.html', user=user)


@admin_bp.route('/users/<int:user_id>/delete', methods=['POST'])
@admin_required
def delete_user(user_id):
    """Delete user"""
    result = AuthService.delete_user(user_id)
    
    if result['success']:
        flash('User deleted successfully', 'success')
    else:
        flash(result['message'], 'error')
    
    return redirect(url_for('admin.list_users'))
