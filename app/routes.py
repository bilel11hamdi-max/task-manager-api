from flask import Blueprint, request, jsonify
from .database import get_db

bp = Blueprint('tasks', __name__, url_prefix='/tasks')


def find_task(task_id):
    """Retourne la tâche demandée, ou None si elle n'existe pas."""
    return get_db().execute(
        'SELECT * FROM tasks WHERE id = ?', (task_id,)
    ).fetchone()


def validate(data):
    """Retourne un message d'erreur, ou None si les données sont valides."""
    if not isinstance(data, dict):
        return 'A JSON object is required'
    if 'title' in data:
        if not isinstance(data['title'], str) or not data['title'].strip():
            return 'Title must be a non-empty string'
    if 'description' in data and not isinstance(data['description'], str):
        return 'Description must be a string'
    if 'done' in data and not isinstance(data['done'], bool):
        return 'Done must be true or false'
    return None


@bp.route('/', methods=['GET'])
def get_tasks():
    """Retourne toutes les tâches."""
    db = get_db()
    tasks = db.execute('SELECT * FROM tasks ORDER BY created_at DESC').fetchall()
    return jsonify([dict(task) for task in tasks]), 200


@bp.route('/', methods=['POST'])
def create_task():
    """Crée une nouvelle tâche."""
    data = request.get_json(silent=True)

    error = validate(data)
    if error:
        return jsonify({'error': error}), 400
    if 'title' not in data:
        return jsonify({'error': 'Title is required'}), 400

    db = get_db()
    cursor = db.execute(
        'INSERT INTO tasks (title, description) VALUES (?, ?)',
        (data['title'], data.get('description', ''))
    )
    db.commit()

    return jsonify(dict(find_task(cursor.lastrowid))), 201


@bp.route('/<int:task_id>', methods=['GET'])
def get_task(task_id):
    """Retourne une tâche par son ID."""
    task = find_task(task_id)

    if task is None:
        return jsonify({'error': 'Task not found'}), 404

    return jsonify(dict(task)), 200


@bp.route('/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    """Modifie une tâche existante."""
    task = find_task(task_id)

    if task is None:
        return jsonify({'error': 'Task not found'}), 404

    data = request.get_json(silent=True)

    error = validate(data)
    if error:
        return jsonify({'error': error}), 400

    db = get_db()
    db.execute(
        'UPDATE tasks SET title = ?, description = ?, done = ? WHERE id = ?',
        (
            data.get('title', task['title']),
            data.get('description', task['description']),
            data.get('done', task['done']),
            task_id,
        )
    )
    db.commit()

    return jsonify(dict(find_task(task_id))), 200


@bp.route('/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Supprime une tâche."""
    if find_task(task_id) is None:
        return jsonify({'error': 'Task not found'}), 404

    db = get_db()
    db.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
    db.commit()

    return jsonify({'message': 'Task deleted'}), 200