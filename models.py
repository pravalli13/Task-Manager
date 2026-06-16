from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

# Initialize the database extension. 
# We don't bind it to the app here yet; we will do that in app.py.
db = SQLAlchemy()

class User(db.Model, UserMixin):
    __tablename__ = 'user'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False) # Will store hashed passwords only
    
    # Relationship to link tasks to this user. 
    # 'backref' automatically adds a 'user' property to the Task model.
    tasks = db.relationship('Task', backref='owner', lazy=True)

class Task(db.Model):
    __tablename__ = 'task'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=True)
    completed = db.Column(db.Boolean, default=False)
    
    # Foreign Key connecting this task to a specific User's ID
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)