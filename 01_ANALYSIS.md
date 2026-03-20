# PHÂN TÍCH HỆ THỐNG QUẢN LÝ THƯ VIỆN

## 1. TỔNG QUAN HỆ THỐNG

### Định nghĩa:
Hệ thống quản lý thư viện cho trường Đại học nhằm:
- Quản lý sách (đầu sách và bản sao)
- Quản lý độc giả (sinh viên)
- Quản lý quy trình mượn/trả sách
- Cung cấp báo cáo thống kê
- Quản lý người dùng hệ thống (Admin, Librarian)

### Phạm vi:
- Chỉ cho phép đăng nhập trước khi sử dụng
- Mỗi độc giả chỉ được mượn 1 cuốn sách tại một thời điểm
- Thủ thư giữ thẻ thư viện khi mượn sách
- Hỗ trợ 2 vai trò: Admin và Librarian

---

## 2. CÁC ACTORS CÓ TRONG HỆ THỐNG

### Actor 1: Admin (Quản trị hệ thống)
Người quản lý hệ thống, có quyền cao nhất:
- Quản lý tài khoản thủ thư
- Phân quyền
- Xem báo cáo thống kê

**Quyền hạn**:
- Thêm/sửa/xóa thủ thư
- Phân quyền truy cập cho thủ thư
- Logout

---

### Actor 2: Librarian (Thủ thư)
Nhân viên thư viện, quản lý sách, độc giả, mượn/trả
**Nhiệm vụ chính**:
- Quản lý đầu sách
- Quản lý bản sao sách
- Quản lý độc giả
- Quản lý chuyên ngành
- Tạo phiếu mượn sách
- Xử lý trả sách
- Xem báo cáo

**Quyền hạn**:
- Tất cả CRUD cho sách, độc giả, chuyên ngành
- Tạo phiếu mượn
- Xử lý trả sách
- Xem báo cáo
- Logout

---

### Actor 3: Student / Reader (Độc giả - Sinh viên)
**Mô tả**: Sinh viên muốn mượn sách (tương tác gián tiếp)
**Trách vụ chính**:
- Đăng ký thẻ thư viện
- Mượn sách
- Trả sách

Sinh viên Không truy cập trực tiếp vào hệ thống, chỉ thực hiện tác vụ thông qua thủ thư

---

## 3. XÁC ĐỊNH USE CASES

### Use Case Categories:

#### A. AUTHENTICATION (XÁC THỰC)
1. **Login** - Đăng nhập vào hệ thống
2. **Logout** - Đăng xuất khỏi hệ thống
3. **Change Password** - Thay đổi mật khẩu (tùy chọn)

#### B. READER MANAGEMENT (QUẢN LÝ ĐỘC GIẢ)
4. **Add Reader** - Thêm độc giả mới (tạo thẻ thư viện)
5. **View Readers** - Xem danh sách độc giả
6. **Update Reader** - Cập nhật thông tin độc giả
7. **Delete Reader** - Xóa độc giả

#### C. BOOK TITLE MANAGEMENT (QUẢN LÝ ĐẦU SÁCH)
8. **Add Book Title** - Thêm đầu sách mới
9. **View Book Titles** - Xem danh sách đầu sách
10. **Update Book Title** - Cập nhật thông tin đầu sách
11. **Delete Book Title** - Xóa đầu sách

#### D. BOOK COPY MANAGEMENT (QUẢN LÝ BẢN SAO SÁCH)
12. **Add Book Copy** - Thêm bản sao sách
13. **View Book Copies** - Xem danh sách bản sao
14. **Update Book Copy Status** - Cập nhật tình trạng bản sao

#### E. SPECIALTY MANAGEMENT (QUẢN LÝ CHUYÊN NGÀNH)
15. **Add Specialty** - Thêm chuyên ngành mới
16. **View Specialties** - Xem danh sách chuyên ngành
17. **Update Specialty** - Cập nhật chuyên ngành
18. **Delete Specialty** - Xóa chuyên ngành

#### F. BORROWING MANAGEMENT (QUẢN LÝ MƯỢN SÁCH)
19. **Create Borrowing Record** - Tạo phiếu mượn
20. **View Borrowing Records** - Xem danh sách phiếu mượn
21. **Check Borrowed Books** - Kiểm tra sách đang được mượn

#### G. RETURNING MANAGEMENT (QUẢN LÝ TRẢ SÁCH)
22. **Return Book** - Xử lý trả sách
23. **Update Book Copy Status on Return** - Cập nhật tình trạng khi trả

#### H. REPORTING (BÁO CÁO THỐNG KÊ)
24. **Most Borrowed Books Report** - Báo cáo sách được mượn nhiều nhất
25. **Unreturned Books Report** - Báo cáo sách chưa trả

#### I. USER MANAGEMENT (QUẢN LÝ NGƯỜI DÙNG)
26. **Add Librarian** - Thêm thủ thư (Admin)
27. **View Librarians** - Xem danh sách thủ thư (Admin)
28. **Update Librarian** - Cập nhật thủ thư (Admin)
29. **Delete Librarian** - Xóa thủ thư (Admin)

---

## 4. CÁC QUY TẮC CÓ TRONG HỆ THỐNG

### Quy tắc Mượn sách:
- Mỗi độc giả chỉ được mượn 1 cuốn sách tại một lần
- Phải có thẻ thư viện hợp lệ
- Thủ thư giữ thẻ thư viện khi mượn
- Sách phải ở tình trạng "Có sẵn" (Available)

### Quy tắc Trả sách:
- Cập nhật tình trạng sách sau khi trả
- Đóng phiếu mượn khi trả sách
- Cập nhật trạng thái độc giả

### Quy tắc Quản lý sách:
- Mỗi đầu sách có thể có nhiều bản sao
- Tình trạng bản sao: Available, Borrowed, Damaged, Lost, In Maintenance

### Quy tắc Tài khoản:
- Username phải duy nhất
- Password phải mã hóa trước khi lưu
- Phân 2 vai trò: Admin, Librarian

---