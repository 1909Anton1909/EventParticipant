from app.Models.Participants import Participant
from app.Models.Events import Event


class ParticipantController:

    @classmethod
    def create(cls, event_id, name, email):
        """Зарегистрировать участника на событие"""
        # Проверяем существование события
        event = Event.get_or_none(Event.id == event_id)
        if not event:
            raise ValueError("Событие не найдено")

        # Проверяем дублирование email
        existing = Participant.get_or_none(
            (Participant.event_id == event_id) &
            (Participant.email == email)
        )
        if existing:
            raise ValueError("Email уже зарегистрирован")

        return Participant.create(
            event_id=event_id,
            name=name,
            email=email
        )

    @classmethod
    def get_event(cls, event_id):
        """Получить список участников события"""
        return Participant.select().where(Participant.event_id == event_id)

    @classmethod
    def delete(cls, participant_id):
        """ Отменить регистрацию участника"""
        Participant.delete().where(Participant.id == participant_id).execute()

if __name__ == "__main__":
    print(ParticipantController.delete(3))



    # participants = ParticipantController.get_event(1)
    # for participant in participants:
    #     print(f"Участник: {participant.name}, Email: {participant.email}")



    # new_participant = ParticipantController.create(
    #     event_id=2,
    #     name="Робулец Антно",
    #     email="ivan@example.com"
    # )
    # print(f"Зарегистрирован участник: {new_participant.name}")