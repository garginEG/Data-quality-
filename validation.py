import logging

logger = logging.getLogger(__name__)

users = [
    {"id": 1, "email": "user1@mail.ru", "age": 25},
    {"id": 2, "email": "user2mail.ru", "age": 30},         
    {"id": 3, "email": "user3@mail.ru", "age": "twenty"},  
    {"id": 4, "email": "user4@mail.ru"},                   
    {"id": 5, "email": "", "age": 17},                     
    {"id": 6, "email": "user6@mail.ru", "age": 40},
    {"id": 6, "email": "user6_duplicate@mail.ru", "age": 22}, 
    {"id": 7, "email": "user7@yandex.ru", "age": 19}
]

orders_data = [
    (1, 'Ноутбук', 1500),
    (1, 'Мышь', 50),
    (6, 'Монитор', 300),
    (99, 'Стол', 200)
]

def validate_user(user: dict, seen_ids: set):
    # 1. Проверка Email
    email = user.get('email') # Берем email
    if not isinstance(email, str) or not email.strip(): # Если это не строка или он пустой
        return "Email отсутствует или пуст"
    if "@" not in email: # Если нет собачки
        return "Email без @"
    if not email.endswith(('.ru' , '.com')):
        return 'Недопустимый домен'
        
    # 2. Проверка Возраста
    age = user.get('age')
    if isinstance(age, bool) or not isinstance(age, int):
        return 'Возраст записан не числом'
    if age < 18:
        return 'Пользователь моложе 18 лет'
    
    
    # 3. Проверка ID
    user_id = user.get('id')
    if not isinstance(user_id, int):
        return 'ID записан не числом'
    if user_id <= 0:
        return 'ID равен или меньше нуля, попробуйте заново'
    if user_id in seen_ids:
        return "Дубликат ID"
    seen_ids.add(user_id)

    return None 


def run_pipeline(users: list[dict]) -> dict:
    seen_ids = set()
    valid_user = []
    invalid_user = []
    for user in users:
        error = validate_user(user, seen_ids)
        if error is None:
            valid_user.append(user)
        else:
            invalid_user.append({'user': user, 'error': error})
            logger.warning(f"Запись отклонена: {error}")

    return {'valid': valid_user, 'invalid': invalid_user}


