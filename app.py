from flask import Flask, render_template, request, redirect, url_for, flash
from flask_mail import Mail, Message
import sqlite3
import os

app = Flask(__name__)
app.secret_key = 'nexifai_secure_key'

# ==========================================================================
# 1. MAIL CONFIGURATION (Using Gmail as an Example)
# ==========================================================================
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'sandhiyakumar03112003@gmail.com'  # <-- Change this to your email ID
app.config['MAIL_PASSWORD'] = 'gtth bbcc hovf pmzv'   # <-- Change this to your App Password
app.config['MAIL_DEFAULT_SENDER'] = 'sandhiyakumar03112003@gmail.com'

mail = Mail(app)

# ==========================================================================
# 2. DATABASE INITIALIZATION (Matching your new Form Fields)
# ==========================================================================
def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    # Updated to hold phone and service parameters instead of a single email field
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT NOT NULL,
            service TEXT NOT NULL,
            message TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

# --- MAIN PAGES ---
@app.route('/')
def home():
    return render_template('home.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/about/our-team')
def team():
    return render_template('team.html')

# ==========================================================================
# 3. CONTACT ROUTE (Processes Form data -> Saves to SQLite -> Dispatches Email)
# ==========================================================================
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        # Capturing variables matching your HTML input 'name' attributes
        name = request.form['name']
        phone = request.form['phone']
        service = request.form['service']
        message = request.form['message']
        
        # Part A: Log to SQLite local database
        try:
            conn = sqlite3.connect('database.db')
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO contacts (name, phone, service, message) 
                VALUES (?, ?, ?, ?)
            ''', (name, phone, service, message))
            conn.commit()
            conn.close()
        except Exception as e:
            print(f"Database Error: {e}")

        # Part B: Build and dispatch email notification
        msg = Message(
            subject=f"New Lead: {service} inquiry from {name}",
            recipients=['your_actual_email@gmail.com']  # <-- Your recipient notification inbox
        )
        msg.body = f"""
        You have received a new contact submission request:
        
        -------------------------------------------------
        Client Name:     {name}
        Contact Number:  {phone}
        Service Needed:  {service}
        Additional Info: {message}
        -------------------------------------------------
        """
        
        try:
            mail.send(msg)
            flash('Thank you for reaching out! Your inquiry has been sent and recorded.', 'success')
        except Exception as e:
            print(f"Mail Delivery Failure: {e}")
            flash('Your information was saved locally, but email notification failed.', 'warning')
            
        return redirect(url_for('contact'))
        
    return render_template('contact.html')

# --- STANDARD SERVICES ---
@app.route('/services/google-workspace')
def google_workspace():
    return render_template('services/google-workspace.html')

@app.route('/services/custom-web-development')
def custom_web():
    return render_template('services/custom-web.html')

# Fixed route to point correctly to custom-mobile.html inside templates
@app.route('/services/custom-mobile-development')
def custom_mobile():
    return render_template('services/custom-mobile.html')

@app.route('/services/ai-agent-solutions')
def ai_agents():
    return render_template('services/ai-agents.html')

# --- ZOHO SUB-FOLDER SERVICES ---
@app.route('/services/zoho-one')
def zoho_one():
    return render_template('services/zoho_implementation/zoho-one.html')

@app.route('/services/zoho-books')
def zoho_books():
    return render_template('services/zoho_implementation/zoho-books.html')

@app.route('/services/zoho-crm')
def zoho_crm():
    return render_template('services/zoho_implementation/zoho-crm.html')

@app.route('/services/zoho-implementation/zoho-creator-app')
def zoho_creator_app():
    return render_template('services/zoho_implementation/zoho-creater-app.html')

@app.route('/services/zoho-implementation')
def zoho_services():
    return render_template('zoho-services.html')

@app.route('/services')
def services():
    return render_template('services.html')

if __name__ == '__main__':
    app.run(debug=True)