# ⚖️ NyayaLite - Judiciary Case Management System

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0+-green.svg)
![SQLite](https://img.shields.io/badge/SQLite-3-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

A lightweight, academic prototype of a Judiciary Case Management System built with Flask and SQLite3, demonstrating database management concepts, CRUD operations, and modern web application architecture.

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Database Schema](#database-schema)
- [Installation](#installation)
- [Usage](#usage)
- [Screenshots](#screenshots)
- [API Endpoints](#api-endpoints)
- [DBMS Concepts Demonstrated](#dbms-concepts-demonstrated)
- [Future Enhancements](#future-enhancements)
- [Contributing](#contributing)
- [License](#license)
- [Contact](#contact)

## 🎯 Overview

NyayaLite is an academic project designed to showcase Database Management System (DBMS) concepts through a practical judiciary case management application. The system provides role-based access control, comprehensive CRUD operations, and demonstrates normalized database design principles.

### Key Objectives

- Implement a 3NF normalized database schema
- Demonstrate foreign key relationships and data integrity
- Showcase Flask routing and templating
- Provide an intuitive Bootstrap-based user interface
- Implement session-based authentication

## ✨ Features

### 🔐 Authentication & Authorization
- Role-based login system (Admin, Clerk, Judge)
- Session management for secure access control
- Protected routes requiring authentication

### 👨‍⚖️ Lawyer Management
- Add new lawyers with unique BAR IDs
- View complete lawyer directory
- Delete lawyer records
- Track specializations and contact information

### 📂 Case Management
- Create new cases with complete details
- Edit existing case information
- View comprehensive case details
- Track case status (Pending, Under Trial, Closed)
- Schedule next hearing dates
- Assign lawyers to cases

### 📅 Hearing History
- Maintain detailed hearing records
- Date-wise hearing tracking
- Remarks and notes for each hearing
- Chronological hearing display

### 📊 Dashboard Analytics
- Total cases count
- Total lawyers count
- Pending cases statistics
- Recent cases overview

## 🛠️ Technology Stack

| Technology | Purpose | Version |
|------------|---------|---------|
| **Python** | Backend Language | 3.7+ |
| **Flask** | Web Framework | 3.0+ |
| **SQLite3** | Database | 3.x |
| **Bootstrap** | Frontend Framework | 5.3 |
| **HTML5/CSS3** | UI Structure & Styling | Latest |
| **Jinja2** | Template Engine | (Bundled with Flask) |

## 📁 Project Structure

```
NyayaLite/
│
├── app.py                      # Main Flask application
├── nyayalite.db               # SQLite database (auto-generated)
├── README.md                   # Project documentation
├── requirements.txt            # Python dependencies               
│
├── templates/                  # HTML templates
   ├── login.html             # Login page
   ├── dashboard.html         # Main dashboard
   ├── lawyers.html           # Lawyers list view
   ├── add_lawyer.html        # Add lawyer form
   ├── cases.html             # Cases list view
   ├── add_case.html          # Add case form
   ├── edit_case.html         # Edit case form
   └── case_details.html      # Case details with hearing history
```

## 🗄️ Database Schema

### Entity-Relationship Diagram

```
┌─────────────┐         ┌──────────────┐         ┌─────────────┐
│    users    │         │   lawyers    │         │    cases    │
├─────────────┤         ├──────────────┤         ├─────────────┤
│ user_id (PK)│         │lawyer_id (PK)│◄────────│case_id (PK) │
│ username    │         │ name         │    1:N  │ title       │
│ password    │         │ contact      │         │ case_type   │
│ role        │         │ bar_id (UQ)  │         │ lawyer_id(FK)│
└─────────────┘         │specialization│         │ status      │
                        └──────────────┘         │next_hearing │
                                                 └─────────────┘
                                                       │ 1:N
                                                       ▼
                                                 ┌─────────────┐
                                                 │  hearings   │
                                                 ├─────────────┤
                                                 │hearing_id(PK)│
                                                 │ case_id (FK)│
                                                 │ date        │
                                                 │ remarks     │
                                                 └─────────────┘
```

### Table Structures

#### 1. users
```sql
CREATE TABLE users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    role TEXT NOT NULL
);
```

#### 2. lawyers
```sql
CREATE TABLE lawyers (
    lawyer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    contact TEXT,
    bar_id TEXT UNIQUE NOT NULL,
    specialization TEXT
);
```

#### 3. cases
```sql
CREATE TABLE cases (
    case_id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    case_type TEXT NOT NULL,
    lawyer_id INTEGER,
    status TEXT DEFAULT 'Pending',
    next_hearing DATE,
    FOREIGN KEY (lawyer_id) REFERENCES lawyers(lawyer_id)
);
```

#### 4. hearings
```sql
CREATE TABLE hearings (
    hearing_id INTEGER PRIMARY KEY AUTOINCREMENT,
    case_id INTEGER,
    date DATE NOT NULL,
    remarks TEXT,
    FOREIGN KEY (case_id) REFERENCES cases(case_id)
);
```

### Relationships

- **users** → Independent table (no foreign keys)
- **lawyers ↔ cases** → One-to-Many (One lawyer can handle multiple cases)
- **cases ↔ hearings** → One-to-Many (One case can have multiple hearings)

### Normalization

The database follows **Third Normal Form (3NF)**:
- ✅ All columns are atomic (1NF)
- ✅ No partial dependencies (2NF)
- ✅ No transitive dependencies (3NF)

## 🚀 Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)
- Git (for cloning repository)

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/NyayaLite.git
cd NyayaLite
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

If `requirements.txt` doesn't exist, install Flask directly:

```bash
pip install flask
```

### Step 4: Initialize Database

The database is automatically created when you first run the application.

```bash
python app.py
```

### Step 5: Access the Application

Open your browser and navigate to:
```
http://127.0.0.1:5000
```

## 📖 Usage

### Default Login Credentials

| Username | Password | Role | Access Level |
|----------|----------|------|--------------|
| admin | admin123 | Admin | Full Access |
| clerk | clerk123 | Clerk | Standard Access |
| judge | judge123 | Judge | View & Update |

### Basic Workflow

#### 1. Login
- Open the application in your browser
- Enter credentials (use admin/admin123 for full access)
- Click "Login"

#### 2. View Dashboard
- After login, you'll see the dashboard with statistics:
  - Total cases count
  - Total lawyers count
  - Pending cases count
  - Recent cases list

#### 3. Manage Lawyers
- Click "Manage Lawyers"
- View all registered lawyers
- Click "Add New Lawyer" to register a new advocate
- Fill in details: Name, Contact, BAR ID, Specialization
- Click "Add Lawyer"

#### 4. Manage Cases
- Click "Manage Cases"
- View all cases with status
- Click "Add New Case" to register a case
- Fill details: Title, Type, Lawyer, Status, Next Hearing Date
- Click "Add Case"

#### 5. View Case Details
- From cases list, click "View" on any case
- See complete case information
- View hearing history
- See assigned lawyer details

#### 6. Edit Cases
- From cases list, click "Edit"
- Update case information
- Change status (Pending → Under Trial → Closed)
- Reschedule hearing dates
- Click "Update Case"

#### 7. Delete Records
- Click "Delete" on any lawyer or case
- Confirm deletion in popup
- Record is permanently removed


## 🔌 API Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/` | Redirect to dashboard or login | No |
| GET/POST | `/login` | User authentication | No |
| GET | `/logout` | Logout user | Yes |
| GET | `/dashboard` | Main dashboard | Yes |
| GET | `/lawyers` | List all lawyers | Yes |
| GET/POST | `/add_lawyer` | Add new lawyer | Yes |
| GET | `/delete_lawyer/<id>` | Delete lawyer | Yes |
| GET | `/cases` | List all cases | Yes |
| GET/POST | `/add_case` | Add new case | Yes |
| GET/POST | `/edit_case/<id>` | Edit case details | Yes |
| GET | `/delete_case/<id>` | Delete case | Yes |
| GET | `/case_details/<id>` | View case details | Yes |

### Request/Response Examples

#### Login Request
```http
POST /login HTTP/1.1
Content-Type: application/x-www-form-urlencoded

username=admin&password=admin123
```

#### Login Response (Success)
```http
HTTP/1.1 302 FOUND
Location: /dashboard
Set-Cookie: session=...
```

#### Add Lawyer Request
```http
POST /add_lawyer HTTP/1.1
Content-Type: application/x-www-form-urlencoded

name=Adv.+John+Doe&contact=9999999999&bar_id=BAR004&specialization=Tax+Law
```

## 🎓 DBMS Concepts Demonstrated

### 1. Normalization
- **1NF**: All attributes contain atomic values
- **2NF**: No partial dependencies on composite keys
- **3NF**: No transitive dependencies

### 2. Primary Keys
- Auto-incrementing integer primary keys in all tables
- Ensures unique identification of records

### 3. Foreign Keys
- `cases.lawyer_id` references `lawyers.lawyer_id`
- `hearings.case_id` references `cases.case_id`
- Maintains referential integrity

### 4. UNIQUE Constraints
- `users.username` - Prevents duplicate usernames
- `lawyers.bar_id` - Ensures unique BAR registration numbers

### 5. DEFAULT Values
- `cases.status` defaults to 'Pending'
- Reduces data entry errors

### 6. CRUD Operations
- **Create**: INSERT statements for adding records
- **Read**: SELECT statements with JOINs
- **Update**: UPDATE statements for modifying data
- **Delete**: DELETE statements with cascade consideration

### 7. Joins
- **LEFT JOIN** in cases listing (includes cases without lawyers)
- Demonstrates relationship querying

### 8. Aggregate Functions
- COUNT(*) for statistics
- ORDER BY for sorting
- LIMIT for pagination

### 9. Transaction Management
- `conn.commit()` for saving changes
- `conn.close()` for resource management

### 10. Data Integrity
- Foreign key constraints prevent orphaned records
- Try-except blocks for constraint violation handling

## 🔮 Future Enhancements

### Phase 1: Security Improvements
- [ ] Password hashing (bcrypt)
- [ ] JWT token authentication
- [ ] Role-based access control (RBAC)
- [ ] CSRF protection
- [ ] SQL injection prevention audit

### Phase 2: Feature Additions
- [ ] Document upload for cases
- [ ] Email notifications for hearings
- [ ] Advanced search and filtering
- [ ] Case status timeline
- [ ] Lawyer performance analytics
- [ ] Calendar view for hearings

### Phase 3: UI/UX Enhancements
- [ ] Dark mode toggle
- [ ] Responsive mobile design
- [ ] Print-friendly case reports
- [ ] Export to PDF functionality
- [ ] Real-time notifications

### Phase 4: Database Optimization
- [ ] Database indexing
- [ ] Query optimization
- [ ] Caching implementation
- [ ] Migration to PostgreSQL/MySQL
- [ ] Database backup system

### Phase 5: Advanced Features
- [ ] Multi-tenant support
- [ ] Integration with court systems
- [ ] Video conferencing integration
- [ ] AI-powered case insights
- [ ] Blockchain for case integrity

## 🧪 Testing

### Manual Testing Checklist

- [ ] User can login with valid credentials
- [ ] User cannot login with invalid credentials
- [ ] Dashboard displays correct statistics
- [ ] Can add a new lawyer
- [ ] Cannot add lawyer with duplicate BAR ID
- [ ] Can view all lawyers
- [ ] Can delete a lawyer
- [ ] Can add a new case
- [ ] Can edit case details
- [ ] Can delete a case (with hearings)
- [ ] Can view case details with hearings
- [ ] Session persists across pages
- [ ] Logout clears session
- [ ] Protected routes redirect if not logged in

### Automated Testing (Future)

```bash
# Install testing dependencies
pip install pytest pytest-flask

# Run tests
pytest tests/
```

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Contribution Guidelines

- Follow PEP 8 style guide for Python code
- Write descriptive commit messages
- Add comments for complex logic
- Update documentation for new features
- Test thoroughly before submitting PR

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

```
MIT License

Copyright (c) 2025 NyayaLite Team

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 📧 Contact

**Project Team:**
- Karan & Kavya - Database Design
- Girish & Isha - Frontend Development
- Laxmi & Harshit - Backend Integration

**Project Link:** [https://github.com/HarshitArora56/Judicial-Management-System-NyayaLite](https://github.com/HarshitArora56/Judicial-Management-System-NyayaLite)


## 🙏 Acknowledgments

- Flask Documentation: https://flask.palletsprojects.com/
- Bootstrap: https://getbootstrap.com/
- SQLite: https://www.sqlite.org/
- Stack Overflow Community
- Our academic mentors and guides

---

## 🎯 Learning Outcomes

Students working on this project will learn:

1. **Database Design**: Normalized schema design, relationships, constraints
2. **Web Development**: Flask routing, templating, form handling
3. **CRUD Operations**: Complete create, read, update, delete cycle
4. **Security**: Basic authentication, session management
5. **Frontend**: Bootstrap framework, responsive design
6. **Version Control**: Git and GitHub workflow
7. **Documentation**: Technical writing and README creation
8. **Problem Solving**: Debugging, error handling, optimization

---

**⭐ If you find this project helpful, please give it a star!**