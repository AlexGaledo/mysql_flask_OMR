
from flask import jsonify, request, Blueprint
from ..database.models import User
from ..extensions import db, bcrypt

auth_bp = Blueprint('auth_bp',__name__)

@auth_bp.route('/sign-up', methods=['POST'])
def sign_up():
    data = request.get_json()
    unhashed = data.get('password')
    hashed_pw = bcrypt.generate_password_hash(unhashed).decode('utf-8')
    new_user = User(
        name = data.get('username'),
        age = data.get('age'),
        password = hashed_pw,
        progress = 0 
    )

    try:
        db.session.add(new_user)
        db.session.commit() 
        return jsonify({'response':'User registed successfully'}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"response": "User registration failed", "error": str(e)}), 500


@auth_bp.route('/sign-in',methods=['POST'])
def sign_in():
    data = request.get_json()
    username = data.get('username')
    hashed_password = data.get('password')
    try:
        found_user = User.query.filter_by(name=username).first()
        

        if not found_user:
            return jsonify({"response": "User not found"}), 404
        
        if not bcrypt.check_password_hash(found_user.password,hashed_password):
            return jsonify({"response": "incorrect password"}), 401
        
        return jsonify({
            "response": "Logged in successfully",
            "name": found_user.name,
            "age": found_user.age,
            "progress": found_user.progress
        })
    
    except Exception as e:
        return jsonify({"response": "User login failed", "error": str(e)})


    

    

