from datetime import datetime
from database import Session, Training, Result, Export


# объединяет методы для работы с тренировками в базе данных
class TrainingRepository:
    def save_training(self, level, results):  # сохраняет завершенную тренировку
        with Session() as session:  # работа с БД
            correct = sum(
                1 for result in results if result.correct
            )  # считает количество правильных ответов
            percent = (
                round(correct / len(results) * 100, 2) if results else 0
            )  # вычисляет процент правильных ответов
            training = Training(
                date=datetime.now().strftime("%Y-%m-%d %H:%M"),
                level=level,
                total=len(results),
                percent=percent,
            )
            session.add(training)  # добавляет созданный объект тренировки в сессию
            session.flush()  # отправляет накопленные изменения в БД в рамках текущей транзакции
            for (
                result
            ) in (
                results
            ):  # одна тренировка может содержать много выполненных заданий и каждый результат нужно сохранить отдельно
                new_result = Result(
                    question=result.task.question,
                    user_answer=result.user_answer,
                    correct_answer=result.task.answer,
                    is_correct=result.correct,
                    training_id=training.id,
                )
                session.add(new_result)
            session.commit()  # подтверждает транзакцию
            return training.id

    def get_training(
        self, training_id
    ):  # создает метод получения одной тренировки по ID
        with Session() as session:  # работа с БД
            training = (
                session.query(Training).filter_by(id=training_id).first()
            )  # проверяет найдена ли тренировка, если нет то None
            return training

    def get_all_trainings(self):  # метод получения всех тренировок
        with Session() as session:  # работа с БД
            return session.query(
                Training
            ).all()  # для просмотра истории тренировко в main()

    def update_training(
        self, training_id, new_level
    ):  # метод для изменения уровня сложности уже сохраненной тренировки
        with Session() as session:  # работа с БД
            training = (
                session.query(Training).filter_by(id=training_id).first()
            )  # ищет тренировку по ID
            if training is not None:
                training.level = (
                    new_level  # если тренировка существует, изменяет уровень
                )
                session.commit()  # подтверждение изменения и сохранение нового уровня в БД
                return True  # подтверждает изменения
            return False

    def delete_training(self, training_id):  # метод удаления тренирлвки
        with Session() as session:  # работа с БД
            training = (
                session.query(Training).filter_by(id=training_id).first()
            )  # ищет тренировку по ID
            if training is not None:
                session.delete(
                    training
                )  # если тренировка существует, то помечаем для удаления
                session.commit()  # подтверждает транзакцию
                return True  # подтверждает изменения
            return False

    # сохранение информации об экспорте
    def save_export(self, file_format, filename):
        with Session() as session:
            export = Export(
                format=file_format,
                filename=filename,
                date=datetime.now().strftime("%Y-%m-%d %H:%M"),
            )
            session.add(export)
            session.commit()

    # получение всех экспортов
    def get_all_exports(self):
        with Session() as session:
            return session.query(Export).all()

    # подсчет экспортов по формату
    def get_export_count(self, file_format):
        with Session() as session:
            return session.query(Export).filter_by(format=file_format).count()

    # удаляет все тренирвоки
    def delete_all_trainings(self):
        with Session() as session:
            session.query(Result).delete()
            session.query(Training).delete()
            session.commit()

    # удаляет все эуспорты
    def delete_all_exports(self):
        with Session() as session:
            session.query(Export).delete()
            session.commit()
