from flask import Flask, render_template, request, redirect, url_for, flash
import re
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this to a random secret key

@app.route('/')
def index():
    return render_template('index.html', current_page='home')

@app.route('/about')
def about():
    return render_template('about.html', current_page='about')

@app.route('/resume')
def resume():
    return render_template('resume.html', current_page='resume')

@app.route('/projects')
def projects():
    return render_template('projects.html', current_page='projects')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        # Get form data
        first_name = request.form.get('firstName', '').strip()
        last_name = request.form.get('lastName', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirmPassword', '')
        
        # Validation
        errors = []
        
        if not first_name:
            errors.append('Please enter your first name.')
        if not last_name:
            errors.append('Please enter your last name.')
        if not email:
            errors.append('Please enter an email address.')
        elif not re.match(r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$', email):
            errors.append('Please enter a valid email address.')
        
        if len(password) < 8:
            errors.append('Password must be at least 8 characters long.')
        elif not re.search(r'[A-Za-z]', password):
            errors.append('Password must contain at least one letter.')
        elif not re.search(r'\d', password):
            errors.append('Password must contain at least one number.')
        
        if password != confirm_password:
            errors.append('Passwords must match.')
        
        if errors:
            for error in errors:
                flash(error, 'error')
            return render_template('contact.html', current_page='contact')
        else:
            # Form is valid, redirect to thank you page
            flash('Thank you for your message! I will get back to you soon.', 'success')
            return redirect(url_for('thank_you'))
    
    return render_template('contact.html', current_page='contact')

@app.route('/thankyou')
def thank_you():
    return render_template('thankyou.html', current_page='contact')

if __name__ == '__main__':
    print("\n" + "="*50)
    print("🚀 Flask Application Starting...")
    print("="*50)
    print("📱 Your website is available at:")
    print("   🌐 http://127.0.0.1:5000")
    print("   🌐 http://localhost:5000")
    print("="*50)
    print("Press CTRL+C to stop the server")
    print("="*50 + "\n")
    app.run(debug=True)
