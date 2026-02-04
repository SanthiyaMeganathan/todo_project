from flask import jsonify, request
from app.db.database import db
from app.models.todo_list import TodoList
from app.models.user import User
from app.routes.api import api_bp

@api_bp.route('/lists', methods=['GET'])
def get_lists():
    lists = TodoList.query.all()
    data =[lst.todo_list_dict() for lst in lists]
    return jsonify(data),200

@api_bp.route('/lists', methods=['POST'])
def create_list():
    data = request.get_json()

    if not data or 'title' not in data:
        return jsonify({'error': 'Title is required'}), 400

    if 'user_id' not in data:
        return jsonify({'error': 'User ID is required'}), 400

    new_list = TodoList(
        title=data['title'],
        description=data.get('description', ''),
        user_id=data['user_id']
    )  

    try: 
        db.session.add(new_list)
        db.session.commit()
        return jsonify(new_list.todo_list_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500      



  
