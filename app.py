from flask import Flask, request, jsonify
app = Flask(__name__)

tasks = []
task_id_counter = 1

#app route path
@app.route('/')
def home():
    return "Task Manger app is running"
#added 

@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify(tasks)


@app.route('/tasks', methods=['POST'])
def add_taks():
    global task_id_counter

    data = request.get_json()

    if not data or 'title' not in data:
        return jsonify({"error": "Task title is required"}), 400

    task = {
        "id" : task_id_counter,
        "title" : data['title']
    }

    tasks.append(task)
    task_id_counter += 1
    return jsonify(task), 201


@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    global tasks

    tasks = [task for task in tasks if task['id'] != task_id]
    return jsonify({"message": "Task deleted"})


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
