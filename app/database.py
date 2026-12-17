import os
import sqlite3
from flask import current_app, g

DATABASE = os.environ.get('DATABASE', 'tasks.db')

def get_db():
    """Crée ou récupère la connexion à la base de données."""
    if 'db' not in g:
        db_path = current_app.config.get('DATABASE', DATABASE)
        g.db = sqlite3.connect(db_path)
        g.db.row_factory = sqlite3.Row
    return g.db


def close_db(e=None):
    """Ferme la connexion à la base de données."""
    db = g.pop('db', None)
    if db is not None:
        db.close()


def init_db():
    """Crée la table des tâches si elle n'existe pas."""
    db = get_db()
    db.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT DEFAULT '',
            done BOOLEAN DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    db.commit()
