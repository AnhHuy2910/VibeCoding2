"""Seed database with demo data"""
from app import create_app, db
from app.models import User, Reader, Specialty, BookTitle, BookCopy, BorrowRecord
from datetime import datetime, timedelta

app = create_app('development')

def seed_database():
    """Add demo data to database"""
    with app.app_context():
        # Clear existing data
        db.drop_all()
        db.create_all()
        
        # Create Users
        admin = User(username='admin', role='Admin')
        admin.set_password('password')
        
        librarian = User(username='librarian', role='Librarian')
        librarian.set_password('password')
        
        db.session.add(admin)
        db.session.add(librarian)
        db.session.commit()
        
        print("✓ Created 2 users")
        
        # Create Specialties
        specialties = [
            Specialty(ma_chuyen_nganh='CN_001', ten_chuyen_nganh='Công nghệ thông tin', mo_ta='IT, Software, Programming'),
            Specialty(ma_chuyen_nganh='CN_002', ten_chuyen_nganh='Kinh tế', mo_ta='Economics, Business'),
            Specialty(ma_chuyen_nganh='CN_003', ten_chuyen_nganh='Quản lý', mo_ta='Management, Administration'),
        ]
        for spec in specialties:
            db.session.add(spec)
        db.session.commit()
        
        print(f"✓ Created {len(specialties)} specialties")
        
        # Create Book Titles
        book_titles = [
            BookTitle(
                ma_dau_sach='DS_001',
                ten_dau_sach='Python Programming',
                nha_xuat_ban='TechBooks',
                so_trang=450,
                kich_thuoc='15x21 cm',
                tac_gia='Guido van Rossum',
                so_luong_sach=3,
                ma_chuyen_nganh='CN_001'
            ),
            BookTitle(
                ma_dau_sach='DS_002',
                ten_dau_sach='Web Development with Flask',
                nha_xuat_ban='WebPress',
                so_trang=380,
                kich_thuoc='15x21 cm',
                tac_gia='Miguel Grinberg',
                so_luong_sach=2,
                ma_chuyen_nganh='CN_001'
            ),
            BookTitle(
                ma_dau_sach='DS_003',
                ten_dau_sach='Database Design',
                nha_xuat_ban='DataBooks',
                so_trang=520,
                kich_thuoc='17x24 cm',
                tac_gia='C.J. Date',
                so_luong_sach=2,
                ma_chuyen_nganh='CN_001'
            ),
        ]
        for title in book_titles:
            db.session.add(title)
        db.session.commit()
        
        print(f"✓ Created {len(book_titles)} book titles")
        
        # Create Book Copies
        book_copies = [
            BookCopy(ma_sach='SC_DS_001_01', ma_dau_sach='DS_001', tinh_trang='Available', ngay_nhap=datetime(2024, 1, 15).date()),
            BookCopy(ma_sach='SC_DS_001_02', ma_dau_sach='DS_001', tinh_trang='Available', ngay_nhap=datetime(2024, 1, 15).date()),
            BookCopy(ma_sach='SC_DS_001_03', ma_dau_sach='DS_001', tinh_trang='Available', ngay_nhap=datetime(2024, 1, 15).date()),
            BookCopy(ma_sach='SC_DS_002_01', ma_dau_sach='DS_002', tinh_trang='Available', ngay_nhap=datetime(2024, 1, 20).date()),
            BookCopy(ma_sach='SC_DS_002_02', ma_dau_sach='DS_002', tinh_trang='Available', ngay_nhap=datetime(2024, 1, 20).date()),
            BookCopy(ma_sach='SC_DS_003_01', ma_dau_sach='DS_003', tinh_trang='Available', ngay_nhap=datetime(2024, 2, 1).date()),
            BookCopy(ma_sach='SC_DS_003_02', ma_dau_sach='DS_003', tinh_trang='Available', ngay_nhap=datetime(2024, 2, 1).date()),
        ]
        for copy in book_copies:
            db.session.add(copy)
        db.session.commit()
        
        print(f"✓ Created {len(book_copies)} book copies")
        
        # Create Readers
        readers = [
            Reader(
                ma_doc_gia='DC_202400001',
                ho_ten='Nguyễn Văn A',
                lop='IT101',
                ngay_sinh=datetime(2004, 5, 15).date(),
                gioi_tinh='Nam',
                sdt='0909123456',
                email='nguyenvana@example.com'
            ),
            Reader(
                ma_doc_gia='DC_202400002',
                ho_ten='Trần Thị B',
                lop='IT102',
                ngay_sinh=datetime(2004, 8, 20).date(),
                gioi_tinh='Nữ',
                sdt='0909234567',
                email='tranthib@example.com'
            ),
            Reader(
                ma_doc_gia='DC_202400003',
                ho_ten='Lê Văn C',
                lop='IT101',
                ngay_sinh=datetime(2004, 3, 10).date(),
                gioi_tinh='Nam',
                sdt='0909345678',
                email='levanc@example.com'
            ),
        ]
        for reader in readers:
            db.session.add(reader)
        db.session.commit()
        
        print(f"✓ Created {len(readers)} readers")
        
        # Create Sample Borrow Records
        borrow_records = [
            BorrowRecord(
                ma_sach='SC_DS_001_01',
                ma_doc_gia='DC_202400001',
                user_id=librarian.user_id,
                ngay_muon=datetime.utcnow().date(),
                ngay_tra_du_kien=(datetime.utcnow() + timedelta(days=14)).date(),
                tinh_trang='Borrowing'
            ),
        ]
        for record in borrow_records:
            db.session.add(record)
        db.session.commit()
        
        print(f"✓ Created {len(borrow_records)} borrow records")
        
        print("\n✅ Database seeded successfully!")
        print("\nDemo Credentials:")
        print("- Admin: admin / password")
        print("- Librarian: librarian / password")

if __name__ == '__main__':
    seed_database()
