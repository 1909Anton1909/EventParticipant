from flask import Flask,jsonify,request
import locale
from app.Routes.EventsRoute import events_bp
from app.Routes.ParticipantsRoute import participants_bp

locale.setlocale(locale.LC_ALL, 'ru_RU.UTF-8')
application = Flask(__name__)

application.register_blueprint(events_bp)
application.register_blueprint(participants_bp)


if __name__ == "__main__":
    application.run(debug=True,port=5111)