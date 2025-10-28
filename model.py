# model.py

# We'll use a simple list to act as our "database"
tasks = []
task_id_counter = 1

class TaskModel:
    """
    The Model component. It handles the data and business logic
    for our tasks. It knows nothing about HTTP or the web.
    """

    def get_all_tasks(self):
        """Retrieves all tasks."""
        return tasks

    def add_task(self, description):
        """Adds a new task to our list."""
        global task_id_counter
        if not description:
            # Business logic: Don't allow empty tasks
            return None
            
        new_task = {
            'id': task_id_counter,
            'description': description,
            'completed': False
        }
        tasks.append(new_task)
        task_id_counter += 1
        return new_task

    def complete_task(self, task_id):
        """Marks a specific task as completed."""
        for task in tasks:
            if task['id'] == task_id:
                task['completed'] = True
                return task
        return None # Task not found