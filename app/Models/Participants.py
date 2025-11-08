from datetime import datetime
from app.Models.Base import *
from app.Models.Events import Event


class Participant(Base):
    id = PrimaryKeyField()
    event_id = ForeignKeyField(Event, backref='participants')
    name = CharField(max_length=255)
    email = CharField(max_length=255)
    created_at = DateTimeField(default=datetime.now)

    class Meta:
        indexes = (
            (('event', 'email'), True),  # Уникальный индекс для предотвращения дублирования
        )


if __name__ == "__main__":
    connect_db().create_tables([Participant])