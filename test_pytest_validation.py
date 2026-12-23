import pytest
from validation import validate_user, users , orders_data



# классический pytest
def test_valid_user_returns_none():
    # Arrange
    user = {"id": 3, "email": "user3@mail.ru", "age": 20}
    seen_ids = set()

    # Act
    result = validate_user(user, seen_ids)

    # Assert
    assert result is None


def test_empty_email_returns_errors():
    # Arrange
    user = {"id": 5, "email": "", "age": 17} 
    seen_ids = set()

    # Act
    result = validate_user(user, seen_ids)

    # Assert
    assert result == 'Email отсутствует или пуст'


def test_none_emaildog_returns_errors():
    # Arrange
    user = {"id": 8, "email": "user8yandex.ru", "age": 19}
    seen_ids = set()

    # Act
    result = validate_user(user, seen_ids)

    # Assert
    assert result == 'Email без @'


def test_email_domen_returns_errors():
    # Arrange
    user = {"id": 9, "email": "user9@yandex.ge", "age": 26}
    seen_ids = set()

    # Act
    result = validate_user(user, seen_ids)

    # Assert
    assert result == 'Недопустимый домен'   


def test_int_age_returns_errors():
    # Arrange
    user = {"id": 9, "email": "user9@yandex.ru", "age": 'twenty two'}
    seen_ids = set()

    # Act
    result = validate_user(user, seen_ids)

    # Assert
    assert result == 'Возраст записан не числом'


def test_underage_age_returns_errors():
    # Arrange
    user = {"id": 9, "email": "user9@yandex.ru", "age": 16}
    seen_ids = set()

    # Act
    result = validate_user(user, seen_ids)

    # Assert
    assert result == 'Пользователь моложе 18 лет'


def test_int_id_returns_errors():
    # Arrange
    user = {"id": 'one', "email": "user9@yandex.ru", "age": 20}
    seen_ids = set()

    # Act
    result = validate_user(user, seen_ids)

    # Assert
    assert result == 'ID записан не числом'


def test_zero_id_returns_errors():
    # Arrange
    user = {"id": 0, "email": "user9@yandex.ru", "age": 22}
    seen_ids = set()

    # Act
    result = validate_user(user, seen_ids)

    # Assert
    assert result == 'ID равен или меньше нуля, попробуйте заново'


def test_duplicate_id_returns_errors():
    # Arrange
    user = {"id": 6, "email": "user6_duplicate@mail.ru", "age": 22}
    seen_ids = {6}

    # Act
    result = validate_user(user, seen_ids)

    # Assert
    assert result == 'Дубликат ID'

