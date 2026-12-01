from datetime import datetime
from database import Session, Training, Result

#
class TrainingRepository:
    def save_training(self, level, results):
        with Session() as session:
            correct = sum(1 for result in results if result.correct)
            percent = round(correct / len(results) * 100, 2) if results else 0
            training = Training(
                date=datetime.now().strftime("%Y-%m-%d %H:%M"),
                level=level,
                total=len(results),
                percent=percent
            )
            session.add(training)
            session.flush() 
            for result in results:
                new_result = Result(
                    question=result.task.question,
                    user_answer=result.user_answer,
                    correct_answer=result.task.answer,
                    is_correct=result.correct,
                    training_id=training.id
                )
                session.add(new_result)
            session.commit()
            return training.id

    def get_training(self, training_id):
        with Session() as session:
            training = session.query(Training).filter_by(id=training_id).first()
            return training

    def get_all_trainings(self):
        with Session() as session:
            return session.query(Training).all()

    def update_training(self, training_id, new_level):
        with Session() as session:
            training = session.query(Training).filter_by(id=training_id).first()
            if training is not None:
                training.level = new_level
                session.commit()

                return True            
            return False

    def delete_training(self, training_id):
        with Session() as session:
            training= session.query(Training).filter_by(id=training_id).first()
            if training is not None:
                session.delete(training)
                session.commit()
                return True
            return False