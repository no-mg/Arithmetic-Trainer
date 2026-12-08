from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    String,
    Boolean,
    ForeignKey,
    Float,
)
from sqlalchemy.orm import relationship, declarative_base, sessionmaker
import os

Base = declarative_base()  # создание базового класса для моделей таблиц


# можель таблицы тренировок
class Training(Base):
    __tablename__ = "trainings"
    id = Column(Integer, primary_key=True)
    date = Column(String)
    level = Column(String)
    total = Column(Integer)
    percent = Column(Float)
    results = relationship("Result", back_populates="training")


# можель таблицы результатов заданий
class Result(Base):
    __tablename__ = "results"
    id = Column(Integer, primary_key=True)
    question = Column(String)
    user_answer = Column(Integer)
    correct_answer = Column(Integer)
    is_correct = Column(Boolean)
    training_id = Column(
        Integer, ForeignKey("trainings.id")
    )  # внешний ключ связывает результат с тренировкой
    training = relationship(
        "Training", back_populates="results"
    )  # получение амой тренировки от результата


# модель таблицы экспортов
class Export(Base):
    __tablename__ = "exports"

    id = Column(Integer, primary_key=True)
    format = Column(String)
    filename = Column(String)
    date = Column(String)


os.makedirs("data", exist_ok=True)
engine = create_engine("sqlite:///data/trainer.db")  # подключение к БД
Session = sessionmaker(bind=engine)  # создание сессий для работы с БД


def create_tables():  # создание таблиц
    Base.metadata.create_all(engine)
