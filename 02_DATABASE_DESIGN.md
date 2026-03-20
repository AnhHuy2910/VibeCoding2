# THIẾT KẾ DATABASE SCHEMA

## ER DIAGRAM (Entity-Relationship Diagram)

```
┌─────────────────┐         ┌──────────────────┐
│     Users       │         │     Readers      │
├─────────────────┤         ├──────────────────┤
│ UserID (PK)     │         │ MaDocGia (PK)    │
│ Username (UK)   │         │ HoTen            │
│ Password (enc)  │         │ Lop              │
│ Role            │         │ NgaySinh         │
│ CreatedAt       │         │ GioiTinh         │
│ UpdatedAt       │         │ CreatedAt        │
└─────────────────┘         └──────────────────┘

┌──────────────────┐        ┌──────────────────┐
│   Specialties    │        │   BookTitles     │
├──────────────────┤        ├──────────────────┤
│ MaChuyenNganh(PK)│◄───────│ MaDauSach (PK)   │
│ TenChuyenNganh   │        │ TenDauSach       │
│ MoTa             │        │ NhaXuatBan       │
│ CreatedAt        │        │ SoTrang          │
│ UpdatedAt        │        │ KichThuoc        │
└──────────────────┘        │ TacGia           │
                            │ SoLuongSach      │
                            │ MaChuyenNganh(FK)│
                            │ CreatedAt        │
                            │ UpdatedAt        │
                            └──────────────────┘
                                     ▲
                                     │
                            ┌────────┴──────────┐
                            │                   │
        ┌───────────────────┴──────────┐  ┌─────┴────────────────┐
        │    BookCopies                │  │ BorrowRecords        │
        ├──────────────────────────────┤  ├──────────────────────┤
        │ MaSach (PK)                  │  │ MaPhieuMuon (PK)     │
        │ MaDauSach (FK)               │  │ MaSach (FK)          │
        │ TinhTrang                    │  │ MaDocGia (FK)        │
        │ NgayNhap                     │  │ UserID (FK)          │
        │ CreatedAt                    │  │ NgayMuon             │
        │ UpdatedAt                    │  │ NgayTra (NULL)       │
        └──────────────────────────────┘  │ TinhTrang            │
                                          │ CreatedAt            │
                                          │ UpdatedAt            │
                                          └──────────────────────┘
```

---

## BẢNG CHI TIẾT (Detailed Tables)

### 1. TABLE: Users
```sql
CREATE TABLE Users (
    UserID INTEGER PRIMARY KEY AUTOINCREMENT,
    Username VARCHAR(50) UNIQUE NOT NULL,
    Password VARCHAR(255) NOT NULL,  -- Hashed password
    Role VARCHAR(20) NOT NULL,        -- 'Admin' or 'Librarian'
    IsActive BOOLEAN DEFAULT 1,
    CreatedAt TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UpdatedAt TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**Constraintы**:
- Username: UNIQUE, NOT NULL
- Password: NOT NULL (mã hóa)
- Role: CHECK IN ('Admin', 'Librarian')
- IsActive: Cho phép soft delete

---

### 2. TABLE: Readers
```sql
CREATE TABLE Readers (
    MaDocGia VARCHAR(20) PRIMARY KEY,
    HoTen VARCHAR(100) NOT NULL,
    Lop VARCHAR(50) NOT NULL,
    NgaySinh DATE NOT NULL,
    GioiTinh VARCHAR(10),            -- 'Nam', 'Nữ'
    SDT VARCHAR(15),
    Email VARCHAR(100),
    IsActive BOOLEAN DEFAULT 1,
    CreatedAt TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UpdatedAt TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**Constraints**:
- MaDocGia: Format "DC_YYYYNNNNN" (e.g., DC_202400001)
- GioiTinh: CHECK IN ('Nam', 'Nữ')
- Email: UNIQUE (optional)

---

### 3. TABLE: Specialties (Chuyên ngành)
```sql
CREATE TABLE Specialties (
    MaChuyenNganh VARCHAR(20) PRIMARY KEY,
    TenChuyenNganh VARCHAR(100) NOT NULL,
    MoTa TEXT,
    IsActive BOOLEAN DEFAULT 1,
    CreatedAt TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UpdatedAt TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**Constraints**:
- MaChuyenNganh: Format "CN_NNNNN"
- TenChuyenNganh: UNIQUE, NOT NULL

---

### 4. TABLE: BookTitles (Đầu sách)
```sql
CREATE TABLE BookTitles (
    MaDauSach VARCHAR(20) PRIMARY KEY,
    TenDauSach VARCHAR(200) NOT NULL,
    NhaXuatBan VARCHAR(100),
    SoTrang INTEGER,
    KichThuoc VARCHAR(50),           -- e.g., "15x21 cm"
    TacGia VARCHAR(100),
    SoLuongSach INTEGER DEFAULT 0,
    MaChuyenNganh VARCHAR(20) NOT NULL,
    MoTa TEXT,
    IsActive BOOLEAN DEFAULT 1,
    CreatedAt TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UpdatedAt TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (MaChuyenNganh) REFERENCES Specialties(MaChuyenNganh)
);
```

**Constraints**:
- MaDauSach: Format "DS_NNNNN"
- TenDauSach: NOT NULL
- SoLuongSach: >= 0
- MaChuyenNganh: Foreign Key (CAN NOT NULL after insert copy)

---

### 5. TABLE: BookCopies (Bản sao sách)
```sql
CREATE TABLE BookCopies (
    MaSach VARCHAR(20) PRIMARY KEY,
    MaDauSach VARCHAR(20) NOT NULL,
    TinhTrang VARCHAR(30),           -- 'Available', 'Borrowed', 
                                     -- 'Damaged', 'Lost', 'InMaintenance'
    NgayNhap DATE NOT NULL,
    GhiChu TEXT,
    IsActive BOOLEAN DEFAULT 1,
    CreatedAt TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UpdatedAt TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (MaDauSach) REFERENCES BookTitles(MaDauSach)
);
```

**Constraints**:
- MaSach: Format "SC_DS_NNNNN_NN" (e.g., SC_DS_00001_01)
- TinhTrang: CHECK IN ('Available', 'Borrowed', 'Damaged', 'Lost', 'InMaintenance')
- NgayNhap: NOT NULL
- MaDauSach: Foreign Key NOT NULL

**Indexes**:
- INDEX on MaDauSach (tìm kiếm nhanh)
- INDEX on TinhTrang (lọc sách có sẵn)

---

### 6. TABLE: BorrowRecords (Phiếu mượn)
```sql
CREATE TABLE BorrowRecords (
    MaPhieuMuon INTEGER PRIMARY KEY AUTOINCREMENT,
    MaSach VARCHAR(20) NOT NULL,
    MaDocGia VARCHAR(20) NOT NULL,
    UserID INTEGER NOT NULL,         -- Thủ thư tạo phiếu
    NgayMuon DATE NOT NULL,
    NgayTraDuKien DATE,              -- Ngày dự kiến trả
    NgayTra DATE,                    -- NULL nếu chưa trả
    TinhTrang VARCHAR(20),           -- 'Borrowing', 'Returned'
    GhiChu TEXT,
    CreatedAt TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UpdatedAt TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (MaSach) REFERENCES BookCopies(MaSach),
    FOREIGN KEY (MaDocGia) REFERENCES Readers(MaDocGia),
    FOREIGN KEY (UserID) REFERENCES Users(UserID)
);
```

**Constraints**:
- NgayMuon: NOT NULL, DEFAULT TODAY
- NgayTra: NULL khi chưa trả
- TinhTrang: CHECK IN ('Borrowing', 'Returned')
- Nhiều BookCopy, nhưng một Borrow Record chỉ có 1 sách
- Kiểm tra: khi mượn, sách phải ở trạng thái 'Available'

**Indexes**:
- INDEX on MaDocGia (tìm phiếu mượn của độc giả)
- INDEX on MaSach (tìm lịch sử mượn của sách)
- INDEX on UserID (phiếu mượn của thủ thư)
- INDEX on NgayTra (tìm sách chưa trả)

---

## TRIGGERS & CONSTRAINTS

### Trigger 1: Khi mượn sách
```
- Kiểm tra: Sách phải có TinhTrang = 'Available'
- Kiểm tra: Độc giả không được có phiếu mượn chưa trả
- Cập nhật BookCopy.TinhTrang → 'Borrowed'
- Cập nhật BookTitle.SoLuongSach (giảm)
```

### Trigger 2: Khi trả sách
```
- Cập nhật BorrowRecord.NgayTra
- Cập nhật BorrowRecord.TinhTrang → 'Returned'
- Cập nhật BookCopy.TinhTrang
- Cập nhật BookTitle.SoLuongSach (tăng, nếu tình trạng bình thường)
```

### Trigger 3: Khi xóa độc giả
```
- Kiểm tra: Độc giả không có phiếu mượn chưa trả
- Nếu có → từ chối xóa
```

---

## RELATIONSHIPS SUMMARY

| Quan hệ | Từ | Đến | Loại | Ghi chú |
|--------|-----|------|------|---------|
| Specialties → BookTitles | MaChuyenNganh | MaChuyenNganh | 1:N | Một chuyên ngành nhiều đầu sách |
| BookTitles → BookCopies | MaDauSach | MaDauSach | 1:N | Một đầu sách nhiều bản sao |
| Readers → BorrowRecords | MaDocGia | MaDocGia | 1:N | Một độc giả nhiều phiếu mượn |
| BookCopies → BorrowRecords | MaSach | MaSach | 1:N | Một bản sao nhiều phiếu mượn |
| Users → BorrowRecords | UserID | UserID | 1:N | Một thủ thư tạo nhiều phiếu |

