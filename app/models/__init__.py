from flask import Flask
from app.db.database import db
from app.config import Config

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)

    with app.app_context():
        from app.models.user import User
        from app.models.todo_list import TodoList
        from app.models.todo_item import TodoItem   

        db.create_all()
        

    return app