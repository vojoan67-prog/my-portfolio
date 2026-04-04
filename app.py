from flask import Flask, render_template, request, jsonify
app = Flask(__name__)
tasks = []
task_id_counter = 1
@app.route('/')
def home():
    """Render the main page"""
    return render_template('index.html')
@app.route('/api/tasks', methods=['POST'])
def add_tasks():
    """Add a new task to the list"""
    global task_id_counter
    data = request.get_json()
    task_text = data.get('text', '')
    if not task_text:
        return jsonify({'error': 'Task text is required'}), 400
    new_task = {
        'id': task_id_counter,
        'text': task_text,
        'completed': False,
        'created_at': 'Just now'
    }
    tasks.append(new_task)
    task_id_counter += 1
    return jsonify(new_task), 201
@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def toggle_task(task_id):
    for task in tasks:
        if task['id'] == task_id:
            task['completed'] = not task['completed']
            return jsonify(task)
    return jsonify({'error': 'Task not found'}), 404
@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    global tasks
    tasks = [task for task in tasks if task['id'] != task_id]
    return jsonify({'message': 'Task deleted'})
if __name__ == '__main__':
    print("Sever starting...")
    print("Open http://localhost:5000 in your browser to view the app.")
    print("Press Ctrl+C to stop the server.")
    app.run(debug=True)