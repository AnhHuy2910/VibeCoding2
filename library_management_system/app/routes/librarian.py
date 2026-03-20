"""Librarian Routes"""
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from app.utils.decorators import librarian_required
from app.services.reader_service import ReaderService
from app.services.book_service import SpecialtyService, BookTitleService, BookCopyService
from app.services.borrowing_service import BorrowService, ReturnService
from app.services.report_service import ReportService
from datetime import datetime

librarian_bp = Blueprint('librarian', __name__, url_prefix='/librarian')

# ===== DASHBOARD =====
@librarian_bp.route('/dashboard', methods=['GET'])
@librarian_required
def dashboard():
    """Librarian dashboard"""
    stats = ReportService.get_library_statistics()
    return render_template('librarian/dashboard.html', stats=stats)


# ===== READER MANAGEMENT =====
@librarian_bp.route('/readers', methods=['GET'])
@librarian_required
def list_readers():
    """List all readers"""
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', None)
    lop = request.args.get('class', None)
    
    result = ReaderService.get_all_readers(page=page, per_page=20, search=search, lop=lop, is_active=True)
    
    return render_template('librarian/readers.html',
                          readers=result['readers'],
                          total=result['total'],
                          pages=result['pages'],
                          current_page=result['current_page'])


@librarian_bp.route('/readers/add', methods=['GET', 'POST'])
@librarian_required
def add_reader():
    """Add new reader"""
    if request.method == 'GET':
        return render_template('librarian/add_reader.html')
    
    ma_doc_gia = request.form.get('ma_doc_gia')
    ho_ten = request.form.get('ho_ten')
    lop = request.form.get('lop')
    ngay_sinh = request.form.get('ngay_sinh')
    gioi_tinh = request.form.get('gioi_tinh')
    sdt = request.form.get('sdt')
    email = request.form.get('email')
    
    ngay_sinh = datetime.strptime(ngay_sinh, '%Y-%m-%d').date() if ngay_sinh else None
    
    result = ReaderService.create_reader(ma_doc_gia, ho_ten, lop, ngay_sinh, gioi_tinh, sdt, email)
    
    if result['success']:
        flash('Reader created successfully', 'success')
        return redirect(url_for('librarian.list_readers'))
    else:
        flash(result['message'], 'error')
        return render_template('librarian/add_reader.html')


@librarian_bp.route('/readers/<ma_doc_gia>/edit', methods=['GET', 'POST'])
@librarian_required
def edit_reader(ma_doc_gia):
    """Edit reader"""
    reader = ReaderService.get_reader(ma_doc_gia)
    
    if not reader:
        flash('Reader not found', 'error')
        return redirect(url_for('librarian.list_readers'))
    
    if request.method == 'GET':
        return render_template('librarian/edit_reader.html', reader=reader)
    
    ho_ten = request.form.get('ho_ten')
    lop = request.form.get('lop')
    ngay_sinh = request.form.get('ngay_sinh')
    gioi_tinh = request.form.get('gioi_tinh')
    sdt = request.form.get('sdt')
    email = request.form.get('email')
    
    ngay_sinh = datetime.strptime(ngay_sinh, '%Y-%m-%d').date() if ngay_sinh else None
    
    result = ReaderService.update_reader(ma_doc_gia, 
                                         ho_ten=ho_ten, 
                                         lop=lop, 
                                         ngay_sinh=ngay_sinh,
                                         gioi_tinh=gioi_tinh,
                                         sdt=sdt,
                                         email=email)
    
    if result['success']:
        flash('Reader updated successfully', 'success')
        return redirect(url_for('librarian.list_readers'))
    else:
        flash(result['message'], 'error')
        return render_template('librarian/edit_reader.html', reader=reader)


@librarian_bp.route('/readers/<ma_doc_gia>/delete', methods=['POST'])
@librarian_required
def delete_reader(ma_doc_gia):
    """Delete reader"""
    result = ReaderService.delete_reader(ma_doc_gia)
    
    if result['success']:
        flash('Reader deleted successfully', 'success')
    else:
        flash(result['message'], 'error')
    
    return redirect(url_for('librarian.list_readers'))


@librarian_bp.route('/readers/<ma_doc_gia>/print-card', methods=['GET'])
@librarian_required
def print_reader_card(ma_doc_gia):
    """Print reader library card"""
    reader = ReaderService.get_reader(ma_doc_gia)
    
    if not reader:
        flash('Reader not found', 'error')
        return redirect(url_for('librarian.list_readers'))
    
    return render_template('librarian/reader_card.html', reader=reader)


# ===== SPECIALTY MANAGEMENT =====
@librarian_bp.route('/specialties', methods=['GET'])
@librarian_required
def list_specialties():
    """List all specialties"""
    page = request.args.get('page', 1, type=int)
    
    result = SpecialtyService.get_all_specialties(page=page, per_page=20)
    
    return render_template('librarian/specialties.html',
                          specialties=result['specialties'],
                          total=result['total'],
                          pages=result['pages'],
                          current_page=result['current_page'])


@librarian_bp.route('/specialties/add', methods=['GET', 'POST'])
@librarian_required
def add_specialty():
    """Add new specialty"""
    if request.method == 'GET':
        return render_template('librarian/add_specialty.html')
    
    ma_chuyen_nganh = request.form.get('ma_chuyen_nganh')
    ten_chuyen_nganh = request.form.get('ten_chuyen_nganh')
    mo_ta = request.form.get('mo_ta')
    
    result = SpecialtyService.create_specialty(ma_chuyen_nganh, ten_chuyen_nganh, mo_ta)
    
    if result['success']:
        flash('Specialty created successfully', 'success')
        return redirect(url_for('librarian.list_specialties'))
    else:
        flash(result['message'], 'error')
        return render_template('librarian/add_specialty.html')


@librarian_bp.route('/specialties/<ma_chuyen_nganh>/edit', methods=['GET', 'POST'])
@librarian_required
def edit_specialty(ma_chuyen_nganh):
    """Edit specialty"""
    specialty = SpecialtyService.get_specialty(ma_chuyen_nganh)
    
    if not specialty:
        flash('Specialty not found', 'error')
        return redirect(url_for('librarian.list_specialties'))
    
    if request.method == 'GET':
        return render_template('librarian/edit_specialty.html', specialty=specialty)
    
    ten_chuyen_nganh = request.form.get('ten_chuyen_nganh')
    mo_ta = request.form.get('mo_ta')
    
    result = SpecialtyService.update_specialty(ma_chuyen_nganh, ten_chuyen_nganh=ten_chuyen_nganh, mo_ta=mo_ta)
    
    if result['success']:
        flash('Specialty updated successfully', 'success')
        return redirect(url_for('librarian.list_specialties'))
    else:
        flash(result['message'], 'error')
        return render_template('librarian/edit_specialty.html', specialty=specialty)


@librarian_bp.route('/specialties/<ma_chuyen_nganh>/delete', methods=['POST'])
@librarian_required
def delete_specialty(ma_chuyen_nganh):
    """Delete specialty"""
    result = SpecialtyService.delete_specialty(ma_chuyen_nganh)
    
    if result['success']:
        flash('Specialty deleted successfully', 'success')
    else:
        flash(result['message'], 'error')
    
    return redirect(url_for('librarian.list_specialties'))


# ===== BOOK TITLE MANAGEMENT =====
@librarian_bp.route('/book-titles', methods=['GET'])
@librarian_required
def list_book_titles():
    """List all book titles"""
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', None)
    ma_chuyen_nganh = request.args.get('specialty', None)
    
    result = BookTitleService.get_all_book_titles(page=page, per_page=20, 
                                                   search=search, 
                                                   ma_chuyen_nganh=ma_chuyen_nganh)
    
    specialties = SpecialtyService.get_all_specialties(page=1, per_page=100)
    
    return render_template('librarian/book_titles.html',
                          book_titles=result['book_titles'],
                          total=result['total'],
                          pages=result['pages'],
                          current_page=result['current_page'],
                          specialties=specialties['specialties'])


@librarian_bp.route('/book-titles/add', methods=['GET', 'POST'])
@librarian_required
def add_book_title():
    """Add new book title"""
    specialties = SpecialtyService.get_all_specialties(page=1, per_page=100)
    
    if request.method == 'GET':
        return render_template('librarian/add_book_title.html', specialties=specialties['specialties'])
    
    ma_dau_sach = request.form.get('ma_dau_sach')
    ten_dau_sach = request.form.get('ten_dau_sach')
    ma_chuyen_nganh = request.form.get('ma_chuyen_nganh')
    nha_xuat_ban = request.form.get('nha_xuat_ban')
    so_trang = request.form.get('so_trang', type=int)
    kich_thuoc = request.form.get('kich_thuoc')
    tac_gia = request.form.get('tac_gia')
    so_luong_sach = request.form.get('so_luong_sach', 0, type=int)
    mo_ta = request.form.get('mo_ta')
    
    result = BookTitleService.create_book_title(
        ma_dau_sach, ten_dau_sach, ma_chuyen_nganh,
        nha_xuat_ban=nha_xuat_ban,
        so_trang=so_trang,
        kich_thuoc=kich_thuoc,
        tac_gia=tac_gia,
        so_luong_sach=so_luong_sach,
        mo_ta=mo_ta
    )
    
    if result['success']:
        flash('Book title created successfully', 'success')
        return redirect(url_for('librarian.list_book_titles'))
    else:
        flash(result['message'], 'error')
        return render_template('librarian/add_book_title.html', specialties=specialties['specialties'])


@librarian_bp.route('/book-titles/<ma_dau_sach>/edit', methods=['GET', 'POST'])
@librarian_required
def edit_book_title(ma_dau_sach):
    """Edit book title"""
    book_title = BookTitleService.get_book_title(ma_dau_sach)
    specialties = SpecialtyService.get_all_specialties(page=1, per_page=100)
    
    if not book_title:
        flash('Book title not found', 'error')
        return redirect(url_for('librarian.list_book_titles'))
    
    if request.method == 'GET':
        return render_template('librarian/edit_book_title.html', book_title=book_title, specialties=specialties['specialties'])
    
    ten_dau_sach = request.form.get('ten_dau_sach')
    ma_chuyen_nganh = request.form.get('ma_chuyen_nganh')
    nha_xuat_ban = request.form.get('nha_xuat_ban')
    so_trang = request.form.get('so_trang', type=int)
    kich_thuoc = request.form.get('kich_thuoc')
    tac_gia = request.form.get('tac_gia')
    mo_ta = request.form.get('mo_ta')
    
    result = BookTitleService.update_book_title(
        ma_dau_sach,
        ten_dau_sach=ten_dau_sach,
        ma_chuyen_nganh=ma_chuyen_nganh,
        nha_xuat_ban=nha_xuat_ban,
        so_trang=so_trang,
        kich_thuoc=kich_thuoc,
        tac_gia=tac_gia,
        mo_ta=mo_ta
    )
    
    if result['success']:
        flash('Book title updated successfully', 'success')
        return redirect(url_for('librarian.list_book_titles'))
    else:
        flash(result['message'], 'error')
        return render_template('librarian/edit_book_title.html', book_title=book_title, specialties=specialties['specialties'])


@librarian_bp.route('/book-titles/<ma_dau_sach>/delete', methods=['POST'])
@librarian_required
def delete_book_title(ma_dau_sach):
    """Delete book title"""
    result = BookTitleService.delete_book_title(ma_dau_sach)
    
    if result['success']:
        flash('Book title deleted successfully', 'success')
    else:
        flash(result['message'], 'error')
    
    return redirect(url_for('librarian.list_book_titles'))


# ===== BOOK COPY MANAGEMENT =====
@librarian_bp.route('/book-copies', methods=['GET'])
@librarian_required
def list_book_copies():
    """List all book copies"""
    page = request.args.get('page', 1, type=int)
    tinh_trang = request.args.get('status', None)
    
    result = BookCopyService.get_all_book_copies(page=page, per_page=20, tinh_trang=tinh_trang)
    
    return render_template('librarian/book_copies.html',
                          book_copies=result['book_copies'],
                          total=result['total'],
                          pages=result['pages'],
                          current_page=result['current_page'])


@librarian_bp.route('/book-copies/add', methods=['GET', 'POST'])
@librarian_required
def add_book_copy():
    """Add new book copy"""
    book_titles = BookTitleService.get_all_book_titles(page=1, per_page=1000)
    
    if request.method == 'GET':
        return render_template('librarian/add_book_copy.html', book_titles=book_titles['book_titles'])
    
    ma_sach = request.form.get('ma_sach')
    ma_dau_sach = request.form.get('ma_dau_sach')
    ngay_nhap = request.form.get('ngay_nhap')
    tinh_trang = request.form.get('tinh_trang', 'Available')
    ghi_chu = request.form.get('ghi_chu')
    
    ngay_nhap = datetime.strptime(ngay_nhap, '%Y-%m-%d').date() if ngay_nhap else None
    
    result = BookCopyService.create_book_copy(ma_sach, ma_dau_sach, ngay_nhap, tinh_trang, ghi_chu)
    
    if result['success']:
        flash('Book copy created successfully', 'success')
        return redirect(url_for('librarian.list_book_copies'))
    else:
        flash(result['message'], 'error')
        return render_template('librarian/add_book_copy.html', book_titles=book_titles['book_titles'])


@librarian_bp.route('/book-copies/<ma_sach>/edit', methods=['GET', 'POST'])
@librarian_required
def edit_book_copy(ma_sach):
    """Edit book copy"""
    book_copy = BookCopyService.get_book_copy(ma_sach)
    book_titles = BookTitleService.get_all_book_titles(page=1, per_page=1000)
    
    if not book_copy:
        flash('Book copy not found', 'error')
        return redirect(url_for('librarian.list_book_copies'))
    
    if request.method == 'GET':
        return render_template('librarian/edit_book_copy.html', book_copy=book_copy, book_titles=book_titles['book_titles'])
    
    ma_dau_sach = request.form.get('ma_dau_sach')
    ngay_nhap = request.form.get('ngay_nhap')
    tinh_trang = request.form.get('tinh_trang')
    ghi_chu = request.form.get('ghi_chu')
    
    ngay_nhap = datetime.strptime(ngay_nhap, '%Y-%m-%d').date() if ngay_nhap else None
    
    result = BookCopyService.update_book_copy(
        ma_sach,
        ma_dau_sach=ma_dau_sach,
        ngay_nhap=ngay_nhap,
        tinh_trang=tinh_trang,
        ghi_chu=ghi_chu
    )
    
    if result['success']:
        flash('Book copy updated successfully', 'success')
        return redirect(url_for('librarian.list_book_copies'))
    else:
        flash(result['message'], 'error')
        return render_template('librarian/edit_book_copy.html', book_copy=book_copy, book_titles=book_titles['book_titles'])


@librarian_bp.route('/book-copies/<ma_sach>/delete', methods=['POST'])
@librarian_required
def delete_book_copy(ma_sach):
    """Delete book copy"""
    result = BookCopyService.delete_book_copy(ma_sach)
    
    if result['success']:
        flash('Book copy deleted successfully', 'success')
    else:
        flash(result['message'], 'error')
    
    return redirect(url_for('librarian.list_book_copies'))


# ===== BORROWING MANAGEMENT =====
@librarian_bp.route('/borrowing', methods=['GET'])
@librarian_required
def list_borrow_records():
    """List all borrow records"""
    page = request.args.get('page', 1, type=int)
    tinh_trang = request.args.get('status', None)
    
    result = BorrowService.get_all_borrow_records(page=page, per_page=20, tinh_trang=tinh_trang)
    
    return render_template('librarian/borrowing.html',
                          records=result['records'],
                          total=result['total'],
                          pages=result['pages'],
                          current_page=result['current_page'])


@librarian_bp.route('/borrowing/add', methods=['GET', 'POST'])
@librarian_required
def create_borrow_record():
    """Create new borrow record"""
    book_copies = BookCopyService.get_all_book_copies(page=1, per_page=1000, tinh_trang='Available')
    readers = ReaderService.get_all_readers(page=1, per_page=1000)
    
    if request.method == 'GET':
        return render_template('librarian/add_borrowing.html', 
                              book_copies=book_copies['book_copies'],
                              readers=readers['readers'])
    
    ma_sach = request.form.get('ma_sach')
    ma_doc_gia = request.form.get('ma_doc_gia')
    ngay_tra_du_kien = request.form.get('ngay_tra_du_kien')
    ghi_chu = request.form.get('ghi_chu')
    
    ngay_tra_du_kien = datetime.strptime(ngay_tra_du_kien, '%Y-%m-%d').date() if ngay_tra_du_kien else None
    
    result = BorrowService.create_borrow_record(
        ma_sach, ma_doc_gia, session['user_id'],
        ngay_tra_du_kien=ngay_tra_du_kien,
        ghi_chu=ghi_chu
    )
    
    if result['success']:
        flash('Borrow record created successfully', 'success')
        return redirect(url_for('librarian.list_borrow_records'))
    else:
        flash(result['message'], 'error')
        return render_template('librarian/add_borrowing.html',
                              book_copies=book_copies['book_copies'],
                              readers=readers['readers'])


# ===== RETURN MANAGEMENT =====
@librarian_bp.route('/returns', methods=['GET'])
@librarian_required
def list_returns():
    """List unreturned books"""
    from datetime import datetime
    unreturned = ReportService.get_unreturned_books_report()
    return render_template('librarian/returns.html', unreturned=unreturned, now=datetime.utcnow())


@librarian_bp.route('/returns/<int:ma_phieu_muon>', methods=['GET', 'POST'])
@librarian_required
def process_return(ma_phieu_muon):
    """Process book return"""
    record = BorrowService.get_borrow_record(ma_phieu_muon)
    
    if not record:
        flash('Borrow record not found', 'error')
        return redirect(url_for('librarian.list_returns'))
    
    if request.method == 'GET':
        return render_template('librarian/process_return.html', record=record)
    
    tinh_trang_sach = request.form.get('tinh_trang_sach', 'Available')
    ghi_chu = request.form.get('ghi_chu')
    
    result = ReturnService.return_book(ma_phieu_muon, tinh_trang_sach, ghi_chu)
    
    if result['success']:
        flash('Book returned successfully', 'success')
        return redirect(url_for('librarian.list_returns'))
    else:
        flash(result['message'], 'error')
        return render_template('librarian/process_return.html', record=record)


# ===== REPORTS =====
@librarian_bp.route('/reports', methods=['GET'])
@librarian_required
def reports():
    """View reports"""
    most_borrowed = ReportService.get_most_borrowed_books(limit=10)
    unreturned = ReportService.get_unreturned_books_report()
    
    return render_template('librarian/reports.html',
                          most_borrowed=most_borrowed,
                          unreturned=unreturned)
