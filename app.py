from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'nyayalite_secret_key_2025'

# Database initialization
def init_db():
    conn = sqlite3.connect('nyayalite.db')
    c = conn.cursor()
    
    # Users table
    c.execute('''CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        role TEXT NOT NULL
    )''')
    
    # Lawyers table
    c.execute('''CREATE TABLE IF NOT EXISTS lawyers (
        lawyer_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        contact TEXT,
        bar_id TEXT UNIQUE NOT NULL,
        specialization TEXT
    )''')
    
    # Cases table
    c.execute('''CREATE TABLE IF NOT EXISTS cases (
        case_id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        case_type TEXT NOT NULL,
        lawyer_id INTEGER,
        status TEXT DEFAULT 'Pending',
        next_hearing DATE,
        FOREIGN KEY (lawyer_id) REFERENCES lawyers(lawyer_id)
    )''')
    
    # Hearings table
    c.execute('''CREATE TABLE IF NOT EXISTS hearings (
        hearing_id INTEGER PRIMARY KEY AUTOINCREMENT,
        case_id INTEGER,
        date DATE NOT NULL,
        remarks TEXT,
        FOREIGN KEY (case_id) REFERENCES cases(case_id)
    )''')
    
    # Insert sample users if not exists
    c.execute("SELECT COUNT(*) FROM users")
    if c.fetchone()[0] == 0:
        sample_users = [
            ('admin', 'admin123', 'Admin'),
            ('clerk', 'clerk123', 'Clerk'),
            ('judge', 'judge123', 'Judge')
        ]
        c.executemany("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", sample_users)
        
        # Sample lawyers
        sample_lawyers = [
            ('Adv. Rajesh Kumar', '9876543210', 'BAR001', 'Criminal Law'),
            ('Adv. Priya Sharma', '9876543211', 'BAR002', 'Civil Law'),
            ('Adv. Vikram Singh', '9876543212', 'BAR003', 'Corporate Law')
        ]
        c.executemany("INSERT INTO lawyers (name, contact, bar_id, specialization) VALUES (?, ?, ?, ?)", sample_lawyers)
        
        # Sample cases
        sample_cases = [
            ('State vs. Accused A', 'Criminal', 1, 'Pending', '2025-10-25'),
            ('Property Dispute - Plot 123', 'Civil', 2, 'Under Trial', '2025-10-22'),
            ('Contract Breach Case', 'Corporate', 3, 'Pending', '2025-10-28')
        ]
        c.executemany("INSERT INTO cases (title, case_type, lawyer_id, status, next_hearing) VALUES (?, ?, ?, ?, ?)", sample_cases)
        
        # Sample hearings
        sample_hearings = [
            (1, '2025-10-15', 'First hearing - Evidence submission'),
            (1, '2025-10-20', 'Witness examination pending'),
            (2, '2025-10-10', 'Property documents verified'),
            (3, '2025-10-18', 'Contract review in progress')
        ]
        c.executemany("INSERT INTO hearings (case_id, date, remarks) VALUES (?, ?, ?)", sample_hearings)
    
    conn.commit()
    conn.close()

# Database helper
def get_db():
    conn = sqlite3.connect('nyayalite.db')
    conn.row_factory = sqlite3.Row
    return conn

# Routes
@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = get_db()
        user = conn.execute("SELECT * FROM users WHERE username = ? AND password = ?", 
                           (username, password)).fetchone()
        conn.close()
        
        if user:
            session['user_id'] = user['user_id']
            session['username'] = user['username']
            session['role'] = user['role']
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid credentials!', 'danger')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully!', 'info')
    return redirect(url_for('login'))

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db()
    total_cases = conn.execute("SELECT COUNT(*) as count FROM cases").fetchone()['count']
    total_lawyers = conn.execute("SELECT COUNT(*) as count FROM lawyers").fetchone()['count']
    pending_cases = conn.execute("SELECT COUNT(*) as count FROM cases WHERE status = 'Pending'").fetchone()['count']
    recent_cases = conn.execute("SELECT * FROM cases ORDER BY case_id DESC LIMIT 5").fetchall()
    conn.close()
    
    return render_template('dashboard.html', 
                          total_cases=total_cases,
                          total_lawyers=total_lawyers,
                          pending_cases=pending_cases,
                          recent_cases=recent_cases)

# Lawyers CRUD
@app.route('/lawyers')
def lawyers():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db()
    lawyers_list = conn.execute("SELECT * FROM lawyers").fetchall()
    conn.close()
    
    return render_template('lawyers.html', lawyers=lawyers_list)

@app.route('/add_lawyer', methods=['GET', 'POST'])
def add_lawyer():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    if request.method == 'POST':
        name = request.form['name']
        contact = request.form['contact']
        bar_id = request.form['bar_id']
        specialization = request.form['specialization']
        
        conn = get_db()
        try:
            conn.execute("INSERT INTO lawyers (name, contact, bar_id, specialization) VALUES (?, ?, ?, ?)",
                        (name, contact, bar_id, specialization))
            conn.commit()
            flash('Lawyer added successfully!', 'success')
        except sqlite3.IntegrityError:
            flash('BAR ID already exists!', 'danger')
        conn.close()
        
        return redirect(url_for('lawyers'))
    
    return render_template('add_lawyer.html')

@app.route('/delete_lawyer/<int:id>')
def delete_lawyer(id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db()
    conn.execute("DELETE FROM lawyers WHERE lawyer_id = ?", (id,))
    conn.commit()
    conn.close()
    
    flash('Lawyer deleted successfully!', 'success')
    return redirect(url_for('lawyers'))

# Cases CRUD
@app.route('/cases')
def cases():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db()
    cases_list = conn.execute("""
        SELECT c.*, l.name as lawyer_name 
        FROM cases c 
        LEFT JOIN lawyers l ON c.lawyer_id = l.lawyer_id
    """).fetchall()
    conn.close()
    
    return render_template('cases.html', cases=cases_list)

@app.route('/add_case', methods=['GET', 'POST'])
def add_case():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db()
    lawyers_list = conn.execute("SELECT * FROM lawyers").fetchall()
    
    if request.method == 'POST':
        title = request.form['title']
        case_type = request.form['case_type']
        lawyer_id = request.form['lawyer_id']
        status = request.form['status']
        next_hearing = request.form['next_hearing']
        
        conn.execute("INSERT INTO cases (title, case_type, lawyer_id, status, next_hearing) VALUES (?, ?, ?, ?, ?)",
                    (title, case_type, lawyer_id, status, next_hearing))
        conn.commit()
        conn.close()
        
        flash('Case added successfully!', 'success')
        return redirect(url_for('cases'))
    
    conn.close()
    return render_template('add_case.html', lawyers=lawyers_list)

@app.route('/edit_case/<int:id>', methods=['GET', 'POST'])
def edit_case(id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db()
    
    if request.method == 'POST':
        title = request.form['title']
        case_type = request.form['case_type']
        lawyer_id = request.form['lawyer_id']
        status = request.form['status']
        next_hearing = request.form['next_hearing']
        
        conn.execute("""UPDATE cases 
                       SET title = ?, case_type = ?, lawyer_id = ?, status = ?, next_hearing = ?
                       WHERE case_id = ?""",
                    (title, case_type, lawyer_id, status, next_hearing, id))
        conn.commit()
        conn.close()
        
        flash('Case updated successfully!', 'success')
        return redirect(url_for('cases'))
    
    case = conn.execute("SELECT * FROM cases WHERE case_id = ?", (id,)).fetchone()
    lawyers_list = conn.execute("SELECT * FROM lawyers").fetchall()
    conn.close()
    
    return render_template('edit_case.html', case=case, lawyers=lawyers_list)

@app.route('/delete_case/<int:id>')
def delete_case(id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db()
    conn.execute("DELETE FROM hearings WHERE case_id = ?", (id,))
    conn.execute("DELETE FROM cases WHERE case_id = ?", (id,))
    conn.commit()
    conn.close()
    
    flash('Case deleted successfully!', 'success')
    return redirect(url_for('cases'))

@app.route('/case_details/<int:id>')
def case_details(id):
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    conn = get_db()
    case = conn.execute("""
        SELECT c.*, l.name as lawyer_name, l.contact, l.bar_id
        FROM cases c 
        LEFT JOIN lawyers l ON c.lawyer_id = l.lawyer_id
        WHERE c.case_id = ?
    """, (id,)).fetchone()
    
    hearings = conn.execute("SELECT * FROM hearings WHERE case_id = ? ORDER BY date DESC", (id,)).fetchall()
    conn.close()
    
    return render_template('case_details.html', case=case, hearings=hearings)

if __name__ == '__main__':
    init_db()

    app.run(host='0.0.0.0', port=5000, debug=False)
