# app.py

from flask import Flask, render_template, request, redirect, url_for
from model import TaskModel # Import the Model

app = Flask(__name__)
model = TaskModel()

@app.route('/')
def index():
    """
    Handles the main route.
    1. Gets all tasks from the Model.
    2. Renders the View, passing the tasks to it.
    """
    tasks = model.get_all_tasks()
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add_task():
    """
    Handles the 'Add Task' form submission.
    1. Gets form data from the user request (View).
    2. Tells the Model to add the new task.
    3. Redirects the user back to the main page.
    """
    description = request.form.get('description')
    model.add_task(description)
    return redirect(url_for('index'))

@app.route('/complete/<int:task_id>')
def complete_task(task_id):
    """
    Handles the 'Complete' link click.
    1. Gets the task_id from the URL (View).
    2. Tells the Model to mark the task as complete.
    3. Redirects the user back to the main page.
    """
    model.complete_task(task_id)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)