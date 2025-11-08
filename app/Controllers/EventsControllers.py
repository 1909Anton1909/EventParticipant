from datetime import datetime
from app.Models.Events import Event


class EventController:

    @classmethod
    def get(cls):
        """Получить список всех событий"""
        return Event.select()


    @classmethod
    def get_upcoming(cls):
        """Получить предстоящие события (дата >= сегодня)"""
        today = datetime.now().date()
        return Event.select().where(Event.date >= today).order_by(Event.date.asc())




    @classmethod
    def add(cls, title, date, location):
        """Создать новое событие"""
        return Event.create(
            title=title,
            date=date,
            location=location
        )

    @classmethod
    def show(cls, id):
        """Получить событие по ID"""
        return Event.get_or_none(Event.id == id)

    @classmethod
    def update(cls, id, **kwargs):
        """Обновить событие по ID"""
        if 'updated_at' not in kwargs:
            kwargs['updated_at'] = datetime.now()

        return Event.update(**kwargs).where(Event.id == id).execute()

    @classmethod
    def delete(cls, id):
        """Удалить событие по ID"""
        return Event.delete().where(Event.id == id).execute()





if __name__ == "__main__":
    # Тестируем метод add
    new_event = EventController.add(
        title="Тестовое событие",
        date=datetime(2024, 12, 31, 19, 0),
        location="Москва"
    )
    print(f"Создано событие: {new_event.title}")


