# THIẾT KẾ UI/UX PAGES

## 1. SITEMAP HỆ THỐNG

```
┌─────────────────────────────────────────────────────────┐
│                    LOGIN PAGE                           │
└────────────┬────────────────────────────────────────────┘
             │
    ┌────────┴─────────────────────┐
    │                              │
    ▼                              ▼
┌──────────────────┐      ┌──────────────────────┐
│  ADMIN DASHBOARD │      │ LIBRARIAN DASHBOARD  │
└────────┬─────────┘      └──────────┬───────────┘
         │                           │
    ┌────┴─────────────┐        ┌────┴──────────────────────┐
    │                  │        │                           │
    ▼                  ▼        ▼                           ▼
┌──────────────┐ ┌──────────┐ ┌─────────┐ ┌──────────────────┐
│ Manage Users │ │Dashboard │ │Manage:  │ │ Manage:          │
│ (Librarians) │ │(Reports) │ │- Readers│ │ - Book Titles    │
│              │ │          │ │- Readers│ │ - Book Copies    │
│ - Add        │ │          │ │- Manage │ │ - Specialties    │
│ - Edit       │ │          │ │ Books   │ │ - Borrowing      │
│ - Delete     │ │          │ │- Returns│ │ - Returns        │
│ - List       │ │          │ │         │ │ - Reports        │
└──────────────┘ └──────────┘ └─────────┘ └──────────────────┘
```

---

## 2. PAGE DETAILS

### PAGE 1: LOGIN PAGE (Trang Đăng Nhập)

**URL**: `/login`

**Layout**:
```
┌─────────────────────────────────────────┐
│   LIBRARY MANAGEMENT SYSTEM             │
│         (Header/Logo)                   │
├─────────────────────────────────────────┤
│                                         │
│         Login Form (Center)             │
│                                         │
│         ┌─────────────────────┐         │
│         │ Username:           │         │
│         │ [_____________]     │         │
│         │ Password:           │         │
│         │ [_____________]     │         │
│         │                     │         │
│         │ [ Login ]           │         │
│         │                     │         │
│         │ Forgot Password?    │         │
│         └─────────────────────┘         │
│                                         │
├─────────────────────────────────────────┤
│            Footer                       │
└─────────────────────────────────────────┘
```

**Fields**:
- Username: text input, required, focus
- Password: password input, required
- Buttons: "Login", "Remember me" (optional)
- Links: "Forgot Password?"

**Validations**:
- Username: required, min 3 chars
- Password: required, min 6 chars
- Show error messages in red

**Roles after login**:
- Admin → Redirect to Admin Dashboard
- Librarian → Redirect to Librarian Dashboard

---

### PAGE 2: ADMIN DASHBOARD (Bảng điều khiển Admin)

**URL**: `/admin/dashboard`

**Layout**:
```
┌──────────────────────────────────────────────┐
│  Logo  │ LIBRARY MANAGEMENT SYSTEM  │ Welcome│
├──────────────────────────────────────────────┤
│                                              │
│  Sidebar Menu    │    Main Content           │
│  ┌────────────┐  │  ┌──────────────────────┐ │
│  │• Dashboard │  │  │                      │ │
│  │• Manage    │  │  │  DASHBOARD STATS     │ │
│  │  Users     │  │  │  ┌──────┬──────┐     │ │
│  │• Reports   │  │  │  │Users │Books │     │ │
│  │• Logout    │  │  │  │ 15   │ 250  │     │ │
│  └────────────┘  │  │  ├──────┼──────┤     │ │
│                  │  │  │Copies │Loans │    │ │
│                  │  │  │ 380   │ 45   │    │ │
│                  │  │  └──────┴──────┘     │ │
│                  │  │                      │ │
│                  │  │  Recent Users        │ │
│                  │  │  • User1             │ │
│                  │  │  • User2             │ │
│                  │  └──────────────────────┘ │
├──────────────────────────────────────────────┤
│  Footer: © 2024 Library Management System    │
└──────────────────────────────────────────────┘
```

**Sections**:
1. **Header**: Logo, Title, User Profile, Logout
2. **Sidebar**: Navigation menu
3. **Stats Cards**: Total Users, Books, Copies, Loans
4. **Recent Activities**: Danh sách người dùng vừa thêm
5. **Quick Actions**: Links to manage sections

---

### PAGE 3: MANAGE USERS (LIBRARIANS) - Admin Only

**URL**: `/admin/users`

**Layout**:
```
Filters: [ Role ▼ ] [ Is Active ▼ ] [ Search ____ ] [ Add Librarian ]

┌───────────────────────────────────────────────────────┐
│ Username │ Role      │ Active │ Created   │ Actions   │
├───────────────────────────────────────────────────────┤
│ lib001   │ Librarian │ Yes    │ 2024-01-01│ Edit/Delete│
│ lib002   │ Librarian │ Yes    │ 2024-01-15│ Edit/Delete│
│ admin    │ Admin     │ Yes    │ 2023-12-01│ Edit/Delete│
└───────────────────────────────────────────────────────┘

Pagination: [ < ] 1 [ > ]  |  Total: 3 records
```

**Features**:
- List all users with pagination
- Filter by role, status
- Search by username
- Add new librarian
- Edit user info
- Delete user (with confirmation)
- Toggle active status

**Dialog: Add/Edit User**:
```
┌──────────────────────────────┐
│ Add New Librarian            │
├──────────────────────────────┤
│ Username: [_______________]  │
│ Password: [_______________]  │
│ Confirm:  [_______________]  │
│ Role: [Admin ▼]              │
│ Active: [ ] Yes              │
│                              │
│ [ Save ]  [ Cancel ]         │
└──────────────────────────────┘
```

---

### PAGE 4: LIBRARIAN DASHBOARD

**URL**: `/librarian/dashboard`

**Similar to Admin Dashboard but with different stats**:
- Total Readers
- Total Books
- Available Copies
- Current Loans
- Unreturned Books Count

**Quick Actions**:
- + Add Reader
- + Add Book Title
- + Create Borrow Record
- + Process Return

---

### PAGE 5: MANAGE READERS

**URL**: `/librarian/readers`

**Layout Similar to Users Page**:
```
Filter: [ Class ▼ ] [ Gender ▼ ] [ Search ____ ] [ Add Reader ]

┌──────────────────────────────────────────────────────────┐
│ Reader ID │ Name      │ Class   │ DOB        │ Gender│Actn│
├──────────────────────────────────────────────────────────┤
│ DC_202400001│ Nguyễn A  │ IT101  │ 2004-05-15 │ Nam  │ •••│
│ DC_202400002│ Trần B    │ IT102  │ 2004-08-20 │ Nữ   │ •••│
└──────────────────────────────────────────────────────────┘
```

**Actions**: View Details, Edit, Delete

**Dialog: Add/Edit Reader**:
```
┌──────────────────────────────────┐
│ Add New Reader                   │
├──────────────────────────────────┤
│ Reader ID: [________________]    │ (Auto-generated)
│ Full Name: [________________]    │
│ Class:     [________________]    │
│ DOB:       [____-__-__]          │
│ Gender:    [Nam/Nữ ▼]           │
│ Phone:     [________________]    │
│ Email:     [________________]    │
│                                  │
│ [ Save ]  [ Cancel ]             │
└──────────────────────────────────┘
```

---

### PAGE 6: MANAGE BOOK TITLES

**URL**: `/librarian/book-titles`

**Layout**:
```
Filter: [ Specialty ▼ ] [ Status ▼ ] [ Search ____ ] [ Add Title ]

┌──────────────────────────────────────────────────────────┐
│ Title ID │ Title Name │ Author  │ Specialty│ Qty │ Actn │
├──────────────────────────────────────────────────────────┤
│ DS_00001 │ Python     │ Guido   │ IT      │ 5   │ •••  │
│ DS_00002 │ Web Dev    │ Kyle    │ IT      │ 3   │ •••  │
└──────────────────────────────────────────────────────────┘
```

**Dialog: Add/Edit Book Title**:
```
┌──────────────────────────────────┐
│ Add Book Title                   │
├──────────────────────────────────┤
│ Title: [______________________]  │
│ Author: [____________________]   │
│ Publisher: [_________________]   │
│ Pages: [□]  Size: [_______]     │
│ Specialty: [Select ▼]            │
│ Quantity: [□]                    │
│ Description: [_____________]     │
│                                  │
│ [ Save ]  [ Cancel ]             │
└──────────────────────────────────┘
```

---

### PAGE 7: MANAGE BOOK COPIES

**URL**: `/librarian/book-copies`

**Layout**:
```
Filter: [ Book Title ▼ ] [ Status ▼ ] [ Search ____ ] [ Add Copy ]

┌────────────────────────────────────────────────────────┐
│ Copy ID  │ Title       │ Status      │ Date In │ Actn  │
├────────────────────────────────────────────────────────┤
│ SC_DS... │ Python      │ Available   │ 2024... │ •••   │
│ SC_DS... │ Python      │ Borrowed    │ 2024... │ •••   │
│ SC_DS... │ Web Dev     │ Damaged     │ 2024... │ •••   │
└────────────────────────────────────────────────────────┘
```

**Status Options**: Available, Borrowed, Damaged, Lost, In Maintenance

---

### PAGE 8: BORROWING MANAGEMENT

**URL**: `/librarian/borrowing`

**Layout**:
```
[ Create New Borrow ] [ Search ____ ]

┌────────────────────────────────────────────────────────┐
│ Borrow ID│ Reader    │ Book       │ Date    │ Status │Actn
├────────────────────────────────────────────────────────┤
│ 001      │ DC_00001  │ Python     │ 2024... │ Active │ •••
│ 002      │ DC_00002  │ Web Dev    │ 2024... │ Active │ •••
└────────────────────────────────────────────────────────┘
```

**Dialog: Create Borrow Record**:
```
┌──────────────────────────────────┐
│ Create Borrow Record             │
├──────────────────────────────────┤
│ Book Copy: [Select ▼]            │
│ Reader ID: [DC_______]           │
│ Borrow Date: [2024-__-__]        │
│ Expected Return: [2024-__-__]    │
│ Notes: [_________________]       │
│                                  │
│ [ Create ]  [ Cancel ]           │
└──────────────────────────────────┘
```

---

### PAGE 9: RETURN MANAGEMENT

**URL**: `/librarian/returns`

**Layout**:
```
┌────────────────────────────────────────────────────────┐
│ Borrow ID│ Reader    │ Book       │ Borrow Date│ Actn   │
├────────────────────────────────────────────────────────┤
│ 001      │ DC_00001  │ Python     │ 2024-01-01│ Return │
│ 002      │ DC_00002  │ Web Dev    │ 2024-01-05│ Return │
└────────────────────────────────────────────────────────┘
```

**Dialog: Process Return**:
```
┌──────────────────────────────────┐
│ Process Return                   │
├──────────────────────────────────┤
│ Reader: DC_00001 (Name)          │
│ Book: Python (ID: SC_...)        │
│ Borrow Date: 2024-01-01          │
│                                  │
│ Book Condition:                  │
│ ○ Good  ○ Damaged  ○ Lost        │
│                                  │
│ Notes: [_________________]       │
│                                  │
│ [ Complete ]  [ Cancel ]         │
└──────────────────────────────────┘
```

---

### PAGE 10: REPORTS

**URL**: `/librarian/reports`

**Sections**:

#### A. Most Borrowed Books Report
```
┌──────────────────────────────┐
│ Most Borrowed Books           │
├──────────────────────────────┤
│ 1. Python          (15 times) │
│ 2. Web Dev         (12 times) │
│ 3. Data Science    (10 times) │
│ 4. AI Basics       ( 8 times) │
│ 5. Database Design ( 5 times) │
└──────────────────────────────┘

[ Export PDF ] [ Export Excel ]
```

#### B. Unreturned Books Report
```
┌──────────────────────────────────┐
│ Unreturned Books                │
├──────────────────────────────────┤
│ Reader │ Book    │ Borrow Date  │
├──────────────────────────────────┤
│ DC_001 │ Python  │ 2024-01-01   │
│ DC_002 │ Web Dev │ 2024-01-05   │
└──────────────────────────────────┘

[ Export PDF ] [ Export Excel ]
```

---

## 3. COMMON UI COMPONENTS

### Navigation Sidebar (Librarian)
```
┌─────────────────────┐
│ ☰ MENU              │
├─────────────────────┤
│ ▸ Dashboard         │
│ ▸ Manage            │
│   ├ Readers         │
│   ├ Book Titles     │
│   ├ Book Copies     │
│   └ Specialties     │
│ ▸ Operations        │
│   ├ Borrowing       │
│   └ Returns         │
│ ▸ Reports           │
│   ├ Most Borrowed   │
│   └ Unreturned      │
│ ▸ Settings          │
│ ▸ Logout            │
└─────────────────────┘
```

### Alert/Toast Messages
```
✓ Success: "Record saved successfully"
⚠ Warning: "This action cannot be undone"
✗ Error: "Failed to save record: [reason]"
ℹ Info: "Please wait while processing..."
```

### Table Actions
```
[...]  ← More options button
- Edit
- Delete
- View Details
- Export
```

---

## 4. RESPONSIVE DESIGN

- **Desktop**: Full layout with sidebar (1200px+)
- **Tablet**: Collapsible sidebar (768px - 1199px)
- **Mobile**: Bottom navigation menu (< 768px)

---

## 5. COLOR SCHEME

- Primary Color: #007bff (Blue)
- Success: #28a745 (Green)
- Warning: #ffc107 (Yellow)
- Danger: #dc3545 (Red)
- Light Background: #f8f9fa
- Dark Text: #212529

