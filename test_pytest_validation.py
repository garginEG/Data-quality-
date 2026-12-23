import pytest
from validation import validate_user, users , orders_data



def test_duplicate_id_returns_errors():
    # Arrange
    user = {"id": 6, "email": "user6_duplicate@mail.ru", "age": 22}
    seen_ids = {6}

    # Act
    result = validate_user(user, seen_ids)

    # Assert
    assert result == 'Дубликат ID'

@pytest.mark.parametrize('user, expected', [
    ({"id": 1, "email": "user1@mail.ru", "age": 25}, None),
    ({"id": 2, "email": "", "age": 30}, 'Email отсутствует или пуст'),
    ({"id": 1, "email": "user1mail.ru", "age": 25},'Email без @'),
    ({"id": 9, "email": "user9@yandex.ge", "age": 26}, 'Недопустимый домен'),
    ({"id": 9, "email": "user9@yandex.ru", "age": 'twenty two'}, 'Возраст записан не числом'),
    ({"id": 9, "email": "user9@yandex.ru", "age": 16}, 'Пользователь моложе 18 лет'),
    ({"id": 'one', "email": "user9@yandex.ru", "age": 20}, 'ID записан не числом'),
    ({"id": 0, "email": "user9@yandex.ru", "age": 22}, 'ID равен или меньше нуля, попробуйте заново'),
    ])
def test_validate_user(user, expected):
    result = validate_user(user, set())
    assert result == expected