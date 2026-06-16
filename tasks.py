from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from models import db, Task

# Define the tasks blueprint
tasks = Blueprint('tasks', __name__)

@tasks.route('/dashboard')
@login_required  # Protects the route; redirects to login if not authenticated
def dashboard():
    # Fetch tasks belonging ONLY to the logged-in user
    user_tasks = Task.query.filter_by(user_id=current_user.id).all()
    return render_template('dashboard.html', tasks=user_tasks, name=current_user.username)

@tasks.route('/task/create', methods=['POST'])
@login_required
def create_task():
    title = request.form.get('title').strip()
    description = request.form.get('description').strip()
    
    if not title:
        flash('Task title cannot be empty.', category='error')
        return redirect(url_for('tasks.dashboard'))
        
    # Instantiate a new Task model linked to the current logged-in user
    new_task = Task(title=title, description=description, user_id=current_user.id)
    db.session.add(new_task)
    db.session.commit()
    
    flash('Task added successfully!', category='success')
    return redirect(url_for('tasks.dashboard'))

@tasks.route('/task/update/<int:task_id>', methods=['POST'])
@login_required
def update_task(task_id):
    task = Task.query.get_or_404(task_id)
    
    # Security check: Ensure the task actually belongs to the logged-in user
    if task.user_id != current_user.id:
        flash('Unauthorized action.', category='error')
        return redirect(url_for('tasks.dashboard'))
        
    # Toggle complete status (True becomes False, False becomes True)
    task.completed = not task.completed
    db.session.commit()
    return redirect(url_for('tasks.dashboard'))

@tasks.route('/task/delete/<int:task_id>', methods=['POST'])
@login_required
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)
    
    # Security check: Ensure the task belongs to the logged-in user
    if task.user_id != current_user.id:
        flash('Unauthorized action.', category='error')
        return redirect(url_for('tasks.dashboard'))
        
    db.session.delete(task)
    db.session.commit()
    
    flash('Task deleted successfully.', category='success')
    return redirect(url_for('tasks.dashboard'))