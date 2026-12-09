from unittest.mock import patch
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import main
from database import Base, Training, Result


def test_user(tmp_path, capsys):
    # подготовка тестовой базы данных
    test_engine = create_engine(f"sqlite:///{tmp_path / 'e2e_test.db'}")
    TestSession = sessionmaker(bind=test_engine)

    def create_test_tables():
        Base.metadata.create_all(test_engine)

    # действия пользователя
    user_inputs = [
        "1",  # Начать тренировку
        "1",  # Категория: Новичок
        "1",  # Уровень: Легкий
        "2",  # Количество заданий
        "0",  # ответ 1 задание
        "0",  # ответ 2 задание
        "2",  # Краткий отчет
        "1",  # Вывести отчет в консоль
        "5",  # Не сохранять экспорт
        "2",  # Дополнительный функционал
        "9",  # Несуществующий пункт меню
        "3",  # Удалить историю тренировок
        "if",  # Подтвердить удаление
        "5",  # Назад
        "3",  # Выход из трейнера
    ]

    try:
        # подменяем ввод и подключение к БД
        with (
            patch("main.create_tables", new=create_test_tables),
            patch("repository.Session", TestSession),
            patch("builtins.input", side_effect=user_inputs),
        ):
            # включаем приложение
            main.main()

        # вывод программки
        output = capsys.readouterr().out

        # завершение тренировки
        assert "Тренировка завершена!" in output
        assert "правильных из 2" in output
        assert "Тренировка сохранена!" in output

        # неправильный выбор в меню
        assert "Неверный выбор" in output

        # удаление истории
        assert "Сейчас сохранено тренировок: 1." in output
        assert "История тренировок удалена." in output

        # выход
        assert "Пока-пока" in output

        # база данных очищена
        with TestSession() as session:
            assert session.query(Training).count() == 0
            assert session.query(Result).count() == 0

    finally:
        test_engine.dispose()
