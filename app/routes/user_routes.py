
from flask import jsonify,request,Blueprint
from ..extensions import db
from ..database.models import User
import logging,traceback

progress_bp = Blueprint("progress_bp", __name__)

@progress_bp.route("/updateProgress",methods=['POST'])
def updateProgress():
    try:
        data = request.get_json()
        username = data.get('username')
        current_progress = data.get('value')
        
        if username is None or current_progress is None:
            return jsonify({"response":"missing fields"}), 400

        current_user = User.query.filter_by(name=username).first()
        if not current_user:
            return jsonify({"response":"user not found"}), 404
    
        current_user.progress += int(current_progress)
        db.session.commit()
        return jsonify({"response":f"updated!, current progress is: {current_user.progress}"}), 200
    except Exception:
        db.session.rollback()
        logging.error(traceback.format_exc())
        return jsonify({"response": "Something went wrong"}), 500


@progress_bp.route("/getProgress",methods=['POST'])   
def getUser():
    try:
        data = request.get_json()
        username = data.get("username")
        current_user = User.query.filter_by(name=username).first()
        if not current_user:
            return jsonify({"response":"user not found"}), 404
        
        return jsonify({"username":username, "progress":current_user.progress}), 200
        
    except Exception:
        logging.error(traceback.format_exc())
        return jsonify({"response":"Something went wrong"}), 500


