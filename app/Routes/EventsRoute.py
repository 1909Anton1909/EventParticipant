from flask import Blueprint, request, jsonify
from datetime import datetime

from app.Controllers.EventsControllers import EventController
from app.Controllers.ParticipantsControllers import ParticipantController

events_bp = Blueprint('events', __name__, url_prefix='/api')



@events_bp.route('/events', methods=['GET'])
def get_events():
    events = EventController.get()
    events_list = []
    for event in events:
        events_list.append({
            'id': event.id,
            'title': event.title,
            'date': event.date.isoformat() if event.date else None,
            'location': event.location
        })
    return jsonify(events_list), 200



@events_bp.route('/events', methods=['POST'])
def create_event():
    data = request.get_json()

    if not data or not data.get('title') or not data.get('date') or not data.get('location'):
        return jsonify({'error': 'Необходимы title, date и location'}), 400

    try:
        event_date = datetime.fromisoformat(data['date'].replace('Z', '+00:00'))
        event = EventController.add(
            title=data['title'],
            date=event_date,
            location=data['location']
        )

        return jsonify({
            'id': event.id,
            'title': event.title,
            'date': event.date.isoformat(),
            'location': event.location
        }), 201

    except ValueError as e:
        return jsonify({'error': str(e)}), 400



@events_bp.route('/events/<int:id>', methods=['GET'])
def get_event(id):
    event = EventController.show(id)
    if not event:
        return jsonify({'error': 'Событие не найдено'}), 404

    return jsonify({
        'id': event.id,
        'title': event.title,
        'date': event.date.isoformat() if event.date else None,
        'location': event.location
    }), 200



@events_bp.route('/events/upcoming', methods=['GET'])
def get_upcoming_events():
    events = EventController.get_upcoming()
    events_list = []
    for event in events:
        events_list.append({
            'id': event.id,
            'title': event.title,
            'date': event.date.isoformat() if event.date else None,
            'location': event.location
        })
    return jsonify(events_list), 200



@events_bp.route('/events/<int:id>/participants', methods=['POST'])
def register_participant(id):
    data = request.get_json()

    if not data or not data.get('name') or not data.get('email'):
        return jsonify({'error': 'Необходимы name и email'}), 400

    try:
        participant = ParticipantController.create(
            event_id=id,
            name=data['name'],
            email=data['email']
        )

        return jsonify({
            'id': participant.id,
            'name': participant.name,
            'email': participant.email,
            'eventId': participant.event_id
        }), 201

    except ValueError as e:
        return jsonify({'error': str(e)}), 400



@events_bp.route('/events/<int:id>/participants', methods=['GET'])
def get_event_participants(id):
    participants = ParticipantController.get_event(id)
    participants_list = []

    for participant in participants:
        participants_list.append({
            'id': participant.id,
            'name': participant.name,
            'email': participant.email,
            'eventId': participant.event_id
        })

    return jsonify(participants_list), 200


@events_bp.route('/events/<int:id>', methods=['DELETE'])
def delete_event(id):
    try:
        EventController.delete(id)
        return jsonify({'message': 'Событие отменено'}), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 400

