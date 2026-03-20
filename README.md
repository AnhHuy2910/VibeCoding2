# 📚 LIBRARY MANAGEMENT SYSTEM

**Hệ thống quản lý thư viện cho trường Đại học**

Một ứng dụng web hoàn chỉnh được xây dựng bằng **Flask (Python)**, **SQLAlchemy ORM**, **SQLite**, **HTML/CSS/JavaScript** và **Bootstrap 5**.


---

## ✨ Tính Năng Chính

### 1. **🔐 Xác Thực & Phân Quyền**
- Đăng nhập bằng tài khoản
- Hai vai trò: **Admin** và **Librarian**
- Bảo mật mật khẩu (hashed với Werkzeug)
- Session-based authentication

### 2. **👥 Quản Lý Độc Giả (Readers)**
- Tạo thẻ thư viện cho sinh viên
- Lưu trữ thông tin: Họ tên, lớp, ngày sinh, giới tính, email, điện thoại
- CRUD: Xem/Sửa/Xóa thông tin độc giả
- Search & filter theo tên, lớp

### 3. **📚 Quản Lý Sách & Chuyên Ngành**
- Quản lý **Đầu Sách** (tên, tác giả, NXB, số trang, kích thước)
- Quản lý **Bản Sao Sách** (từng cuốn, tình trạng, ngày nhập)
- Quản lý **Chuyên Ngành** (CNTT, Kinh tế, Luật, ...)
- Phân loại sách theo Chuyên Ngành
- Theo dõi tình trạng sách: Available, Borrowed, Damaged, Lost, In Maintenance

### 4. **📖 Quản Lý Mượn/Trả Sách**
- Tạo phiếu mượn sách
- Quy tắc: Mỗi độc giả chỉ mượn **1 cuốn tại một lần**
- Xử lý trả sách và cập nhật tình trạng
- Ghi chú & ngày trả dự kiến

### 5. **📊 Báo Cáo Thống Kê**
- Sách được mượn nhiều nhất
- Danh sách sách chưa trả
- Thống kê tổng thể (readers, books, copies, active loans)
- Dashboard statistics cho Admin & Librarian

### 6. **👨‍💼 Quản Lý Tài Khoản (Admin Only)**
- Quản lý tài khoản Librarian
- Thêm/Sửa/Xóa người dùng
- Phân quyền (Admin/Librarian)
- Kích hoạt/Vô hiệu hóa tài khoản

---

## 📋 Yêu Cầu Hệ Thống

| Yêu Cầu | Phiên Bản |
|---------|-----------|
| **Python** | 3.8+ |
| **pip** | mới nhất |
| **Git** | (tuỳ chọn) |
| **Browser** | Chrome, Firefox, Safari, Edge |

---

## 🚀 Hướng Dẫn Cài Đặt

### Step 1: Điều Hướng Vào Thư Mục Dự Án
```bash
cd VIBECODING-2/library_management_system
```

### Step 2: Tạo Virtual Environment (Tuỳ Chọn nhưng Khuyến Nghị)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Cài Đặt Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Seeding Database Với Dữ Liệu Demo
```bash
# Tuỳ chọn - nếu muốn thêm dữ liệu mẫu
python seed.py
```

### Step 5: Chạy Ứng Dụng
```bash
python run.py
```

### Step 6: Mở Trình Duyệt
```
http://localhost:5000
```

**✅ Ứng dụng sẽ chạy tại:** `http://localhost:5000`

---

## 🔐 Tài Khoản Mặc Định

Sau khi cài đặt, bạn có thể đăng nhập với các tài khoản mẫu:

| Vai Trò | Username | Password | Quyền |
|---------|----------|----------|-------|
| **Admin** | `admin` | `password` | Quản lý người dùng, xem báo cáo |
| **Librarian** | `librarian` | `password` | Quản lý sách, độc giả, mượn/trả |

---

## 📁 Cấu Trúc Dự Án

```
VIBECODING-2/
│
├── 01_ANALYSIS.md                    # Phân tích hệ thống & use cases
├── 02_DATABASE_DESIGN.md             # Thiết kế schema & ER diagram
├── 03_UI_DESIGN.md                   # Thiết kế UI/UX
├── 04_ARCHITECTURE.md                # Kiến trúc hệ thống
├── BAO_CAO_DU_AN.md                 # Báo cáo dự án
├── KIEM_TRA_PHU_HOP_THIET_KE_VS_CODE.md  # Kiểm tra compliance
├── TONG_HOP_NHANH.md                # Tóm tắt nhanh
├── README.md                         # File hướng dẫn này
│
└── library_management_system/        # Ứng dụng chính
    │
    ├── app/                          # Thư mục ứng dụng Flask
    │   ├── __init__.py              # Flask app initialization
    │   │
    │   ├── models/                   # ORM Models (SQLAlchemy)
    │   │   ├── __init__.py
    │   │   ├── user.py              # User model
    │   │   ├── reader.py            # Reader model
    │   │   ├── specialty.py         # Specialty model
    │   │   ├── book_title.py        # BookTitle model
    │   │   ├── book_copy.py         # BookCopy model
    │   │   └── borrow_record.py     # BorrowRecord model
    │   │
    │   ├── routes/                   # Flask Blueprints (Routes/Controllers)
    │   │   ├── __init__.py
    │   │   ├── auth.py              # Login/Logout routes
    │   │   ├── admin.py             # Admin management routes
    │   │   └── librarian.py         # Librarian operation routes
    │   │
    │   ├── services/                 # Business Logic
    │   │   ├── __init__.py
    │   │   ├── auth_service.py      # Authentication logic
    │   │   ├── reader_service.py    # Reader management
    │   │   ├── book_service.py      # Book management
    │   │   ├── borrowing_service.py # Borrowing logic
    │   │   └── report_service.py    # Report generation
    │   │
    │   ├── utils/                    # Utilities
    │   │   ├── __init__.py
    │   │   ├── decorators.py        # Auth decorators
    │   │   ├── helpers.py           # Helper functions
    │   │   └── constants.py         # Application constants
    │   │
    │   ├── static/                   # Static assets
    │   │   ├── css/
    │   │   │   └── style.css        # Main stylesheet
    │   │   └── js/
    │   │       └── app.js           # JS utilities
    │   │
    │   └── templates/                # HTML Templates
    │       ├── base.html            # Base template
    │       ├── auth/
    │       │   └── login.html       # Login page
    │       ├── admin/
    │       │   ├── dashboard.html
    │       │   ├── users.html
    │       │   ├── add_user.html
    │       │   └── edit_user.html
    │       └── librarian/
    │           ├── dashboard.html
    │           ├── readers.html
    │           ├── book_titles.html
    │           ├── book_copies.html
    │           ├── specialties.html
    │           ├── borrowing.html
    │           ├── returns.html
    │           └── reports.html
    │
    ├── config.py                    # Flask configuration
    ├── run.py                       # Application entry point
    ├── seed.py                      # Database seeding script
    ├── requirements.txt             # Python dependencies
    ├── database.db                  # SQLite database file
    └── instance/                    # Flask instance folder

```

---

## 📊 Database Schema

### Các Bảng Chính:

#### 1. **Users** - Tài Khoản Người Dùng
```
├─ user_id (PK, Integer)
├─ username (String, UNIQUE)
├─ password_hash (String)
├─ role (String) → 'Admin' atau 'Librarian'
├─ is_active (Boolean)
├─ created_at (DateTime)
└─ updated_at (DateTime)
```

#### 2. **Readers** - Thông Tin Độc Giả
```
├─ ma_doc_gia (PK, String) → Format: DC_YYYYNNNNN
├─ ho_ten (String, NOT NULL)
├─ lop (String)
├─ ngay_sinh (Date)
├─ gioi_tinh (String) → 'Nam' / 'Nữ'
├─ sdt (String)
├─ email (String, UNIQUE)
├─ is_active (Boolean)
├─ created_at (DateTime)
└─ updated_at (DateTime)
```

#### 3. **Specialties** - Chuyên Ngành
```
├─ ma_chuyen_nganh (PK, String) → Format: CN_NNNNN
├─ ten_chuyen_nganh (String, UNIQUE)
├─ mo_ta (Text)
├─ is_active (Boolean)
├─ created_at (DateTime)
└─ updated_at (DateTime)
```

#### 4. **BookTitles** - Đầu Sách
```
├─ ma_dau_sach (PK, String) → Format: DS_NNNNN
├─ ten_dau_sach (String)
├─ nha_xuat_ban (String)
├─ so_trang (Integer)
├─ kich_thuoc (String)
├─ tac_gia (String)
├─ so_luong_sach (Integer)
├─ ma_chuyen_nganh (FK) → Specialties
├─ mo_ta (Text)
├─ is_active (Boolean)
├─ created_at (DateTime)
└─ updated_at (DateTime)
```

#### 5. **BookCopies** - Bản Sao Sách
```
├─ ma_sach (PK, String) → Format: SC_DS_NNNNN_NN
├─ ma_dau_sach (FK) → BookTitles
├─ tinh_trang (String) → Available/Borrowed/Damaged/Lost/InMaintenance
├─ ngay_nhap (Date)
├─ ghi_chu (Text)
├─ is_active (Boolean)
├─ created_at (DateTime)
└─ updated_at (DateTime)
```

#### 6. **BorrowRecords** - Phiếu Mượn
```
├─ ma_phieu_muon (PK, Integer) → Auto-increment
├─ ma_sach (FK) → BookCopies
├─ ma_doc_gia (FK) → Readers
├─ user_id (FK) → Users (Librarian who created)
├─ ngay_muon (Date)
├─ ngay_tra_du_kien (Date)
├─ ngay_tra (Date) → NULL nếu chưa trả
├─ tinh_trang (String) → 'Borrowing' / 'Returned'
├─ ghi_chu (Text)
├─ created_at (DateTime)
└─ updated_at (DateTime)
```

### Relationships:
```
Specialties ──1──N── BookTitles
BookTitles ──1──N── BookCopies
Readers ──1──N── BorrowRecords
BookCopies ──1──N── BorrowRecords
Users ──1──N── BorrowRecords
```

---

## 👥 Hướng Dẫn Sử Dụng Chi Tiết

### 📍 **Cho Admin (Quản Trị Viên)**

#### 1. Đăng Nhập
```
URL: http://localhost:5000/login
Username: admin
Password: password
```

#### 2. Dashboard Admin
- Xem tổng thể: Tổng users, sách, bản sao, phiếu mươn
- Truy cập: Menu → Dashboard

#### 3. Quản Lý Tài Khoản (Users)
**Xem Danh Sách:**
- Menu → Manage Users
- Lọc theo role, status
- Search theo username

**Thêm Librarian:**
1. Nhấp "+ Add User"
2. Điền thông tin:
   - Username (duy nhất)
   - Password (mã hóa tự động)
   - Role: Librarian hoặc Admin
3. Nhấp "Create User"

**Sửa Librarian:**
1. Nhấp "Edit" trên dòng người dùng
2. Cập nhật thông tin
3. Lưu thay đổi

**Xóa Librarian:**
1. Nhấp "Delete" trên dòng người dùng
2. Xác nhận xóa

#### 4. Xem Báo Cáo
- Menu → Reports → Xem các báo cáo thống kê

---

### 📍 **Cho Librarian (Thủ Thư)**

#### 1. Đăng Nhập
```
URL: http://localhost:5000/login
Username: librarian
Password: password
```

#### 2. Dashboard Librarian
- Xem thống kê: Độc giả, sách, bản sao, phiếu mươn chưa trả
- Truy cập: Menu → Dashboard
- Quick actions: Thêm độc giả, sách, phiếu mương

#### 3. Quản Lý Độc Giả (Readers)

**Xem Danh Sách Độc Giả:**
```
Menu → Manage → Readers
```

**Thêm Độc Giả:**
1. Nhấp "+ Add Reader"
2. Điền thông tin:
   - **Reader ID**: DC_YYYYNNNNN (ví dụ: DC_202400001)
   - **Full Name**: Họ và tên
   - **Class**: Tên lớp (ví dụ: IT101)
   - **Date of Birth**: Ngày sinh
   - **Gender**: Nam/Nữ
   - **Phone**: (tuỳ chọn)
   - **Email**: (tuỳ chọn)
3. Nhấp "Create Reader"

**Sửa Thông Tin Độc Giả:**
1. Menu → Readers
2. Nhấp "Edit" trên dòng độc giả
3. Cập nhật thông tin
4. Lưu thay đổi

**Xóa Độc Giả:**
1. Nhấp "Delete"
2. ⚠️ Lưu ý: Không thể xóa nếu độc giả còn phiếu mươn chưa trả

**Tìm Kiếm Độc Giả:**
1. Nhập tên hoặc ID vào search box
2. (tuỳ chọn) Lọc theo lớp
3. Nhấp "Search"

---

#### 4. Quản Lý Chuyên Ngành (Specialties)

**Xem/Thêm/Sửa/Xóa:**
```
Menu → Manage → Specialties
```

Quy trình tương tự như quản lý độc giả.

---

#### 5. Quản Lý Sách (Book Titles & Copies)

**A. Quản Lý Đầu Sách (Book Titles)**

Xem & Quản Lý:
```
Menu → Manage → Book Titles
```

Thêm Đầu Sách:
1. Nhấp "+ Add Book Title"
2. Điền thông tin:
   - **Title**: Tên sách
   - **Author**: Tác giả
   - **Publisher**: Nhà xuất bản
   - **Number of Pages**: Số trang
   - **Size**: Kích thước (ví dụ: 15x21 cm)
   - **Specialty**: Chọn chuyên ngành
   - **Description**: Mô tả sách
3. Nhấp "Create Book Title"

**B. Quản Lý Bản Sao Sách (Book Copies)**

Xem & Quản Lý:
```
Menu → Manage → Book Copies
```

Thêm Bản Sao:
1. Nhấp "+ Add Book Copy"
2. Chọn đầu sách
3. Chọn ngày nhập
4. Thêm ghi chú (tuỳ chọn)
5. Nhấp "Create Copy"

Cập Nhật Tình Trạng:
1. Nhấp "Edit" trên bản sao
2. Chọn tình trạng: Available, Borrowed, Damaged, Lost, InMaintenance
3. Lưu thay đổi

---

#### 6. Quản Lý Mượn Sách (Borrowing)

**Xem Danh Sách Phiếu Mượn:**
```
Menu → Operations → Borrowing
```

**Tạo Phiếu Mượn:**
1. Nhấp "+ Create New Borrow"
2. Điền thông tin:
   - **Book Copy**: Chọn sách (phải Available)
   - **Reader ID**: Chọn độc giả
   - **Expected Return Date**: Ngày dự kiến trả (tuỳ chọn)
   - **Notes**: Ghi chú (tuỳ chọn)
3. Nhấp "Create Borrow"

⚠️ **Lưu Ý:**
- Sách phải ở trạng thái "Available"
- Độc giả không được có phiếu mượn chưa trả
- Mỗi độc giả chỉ được mượn 1 cuốn tại 1 lần

---

#### 7. Quản Lý Trả Sách (Returns)

**Xem Danh Sách Phiếu Trả:**
```
Menu → Operations → Returns
```

**Xử Lý Trả Sách:**
1. Chọn phiếu cần trả từ danh sách Borrowing
2. Nhấp "Process Return"
3. Chọn tình trạng sách khi trả:
   - ✅ **Good** - Sách tốt (→ Available)
   - ⚠️ **Damaged** - Sách hư hỏng
   - ❌ **Lost** - Sách mất
4. Thêm ghi chú nếu cần
5. Nhấp "Complete Return"

---

#### 8. Xem Báo Cáo (Reports)

```
Menu → Reports
```

**Báo Cáo Có Sẵn:**
1. **Most Borrowed Books** - Top sách được mượn nhiều nhất
2. **Unreturned Books** - Danh sách sách chưa trả
3. **Library Statistics** - Thống kê tổng thể hệ thống

---

## 🎯 Quyền Hạn Người Dùng

### Admin Permissions:
| Chức Năng | Admin | Librarian |
|-----------|-------|-----------|
| Login | ✅ | ✅ |
| Dashboard | ✅ | ✅ |
| Manage Users | ✅ | ❌ |
| Manage Readers | ❌ | ✅ |
| Manage Books | ❌ | ✅ |
| Manage Specialties | ❌ | ✅ |
| Create Borrow Record | ❌ | ✅ |
| Process Return | ❌ | ✅ |
| View Reports | ✅ | ✅ |
| Logout | ✅ | ✅ |

---

## 🔧 Khắc Phục Sự Cố

### ❌ Lỗi "Import Error" / "Module Not Found"

**Giải Pháp:**
```bash
pip install -r requirements.txt --upgrade
pip install Flask Flask-SQLAlchemy Werkzeug
```

---

### ❌ Lỗi Database

**Giải Pháp:**
```bash
# Xóa file database cũ
rm database.db

# Chạy lại ứng dụng sẽ tạo database mới
python run.py
```

---

### ❌ Cổng 5000 Đã Được Sử Dụng

**Giải Pháp:**
```bash
# Chạy với cổng khác
python run.py --port 8000
# hoặc chỉnh sửa trong run.py
```

---

### ❌ Lỗi "Database is Locked"

**Giải Pháp:**
```bash
# Đóng tất cả Flask processes
# Xóa database
rm database.db
# Chạy lại
python run.py
```

---

### ❌ Lỗi Authentication / Login không hoạt động

**Giải Pháp:**
```bash
# Kiểm tra database có chứa users
sqlite3 database.db "SELECT * FROM users;"

# Nếu trống, chạy seed.py
python seed.py
```

---

### ❌ Quên Password

**Giải Pháp:**
```bash
# Reset database và seed lại
rm database.db
python seed.py
```

---