from flask import Blueprint, jsonify
from app.Controllers.ParticipantsControllers import ParticipantController

participants_bp = Blueprint('participants', __name__, url_prefix='/api')



@participants_bp.route('/participants/<int:id>', methods=['DELETE'])
def delete_participant(id):
    try:
        ParticipantController.delete(id)
        return jsonify({'message': 'Регистрация участника отменена'}), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 400