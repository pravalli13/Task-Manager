from flask import Blueprint, render_template, redirect,  url_for, request, flash
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, logout_user, login_required, current_user
from models import db, User

# Define the authentication blueprint
auth = Blueprint('auth', __name__)

@auth.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('tasks.dashboard')) # Redirect if already logged in
        
    if request.method == 'POST':
        username = request.form.get('username').strip()
        password = request.form.get('password')
        
        # Validation: Check if user already exists
        user_exists = User.query.filter_by(username=username).first()
        if user_exists:
            flash('Username already exists.', category='error')
            return redirect(url_for('auth.register'))
            
        if len(username) < 3:
            flash('Username must be at least 3 characters.', category='error')
            return redirect(url_for('auth.register'))
            
        if len(password) < 6:
            flash('Password must be at least 6 characters.', category='error')
            return redirect(url_for('auth.register'))

        # Securely hash the password and save the user
        hashed_password = generate_password_hash(password, method='scrypt')
        new_user = User(username=username, password=hashed_password)
        
        db.session.add(new_user)
        db.session.commit()
        
        flash('Account created successfully! Please log in.', category='success')
        return redirect(url_for('auth.login'))

    # If GET request, display the registration page
    return render_template('register.html')

@auth.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('tasks.dashboard'))

    if request.method == 'POST':
        username = request.form.get('username').strip()
        password = request.form.get('password')

        user = User.query.filter_by(username=username).first()
        
        # Check if user exists and password matches the hash
        if user and check_password_hash(user.password, password):
            login_user(user, remember=True)
            return redirect(url_for('tasks.dashboard'))
        else:
            flash('Incorrect username or password.', category='error')

    return render_template('login.html')

@auth.route('/logout')
@login_required  # This route is protected; only logged-in users can trigger it
def logout():
    logout_user()
    flash('Logged out successfully.', category='success')
    return redirect(url_for('auth.login'))