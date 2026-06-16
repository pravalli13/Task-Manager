import os
# Added redirect and url_for to the flask import line below
from flask import Flask, redirect, url_for 
from flask_login import LoginManager
from models import db, User
from auth import auth
from tasks import tasks

app = Flask(__name__)

# Configuration
app.config['SECRET_KEY'] = 'super-secret-dev-key-change-this-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize extensions with the app instance
db.init_app(app)

# Set up Flask-Login
login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Create the database tables automatically when the app starts
with app.app_context():
    db.create_all()

# Home route automatically redirects to login screen
@app.route('/')
def home():
    return redirect(url_for('auth.login'))

# Register blueprints
app.register_blueprint(auth, url_prefix='/')
app.register_blueprint(tasks, url_prefix='/')

if __name__ == '__main__':
    app.run(debug=True)