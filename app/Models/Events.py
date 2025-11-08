from datetime import datetime
from app.Models.Base import *


class Event(Base):
    id = PrimaryKeyField()
    title = CharField(max_length=255)
    date = DateTimeField()
    location = CharField(max_length=255)
    created_at = DateTimeField(default=datetime.now)
    updated_at = DateTimeField(default=datetime.now)


if __name__ == "__main__":
    connect_db().create_tables([Event])