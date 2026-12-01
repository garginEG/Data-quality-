import psycopg




users = [
    {"id": 1, "email": "user1@mail.ru", "age": 25},
    {"id": 2, "email": "user2mail.ru", "age": 30},         # Нет @
    {"id": 3, "email": "user3@mail.ru", "age": "twenty"},  # Возраст строка
    {"id": 4, "email": "user4@mail.ru"},                   # Нет возраста
    {"id": 5, "email": "", "age": 17},                     # Пустой email, возраст < 18
    {"id": 6, "email": "user6@mail.ru", "age": 40},
    {"id": 6, "email": "user6_duplicate@mail.ru", "age": 22}, # Дубль ID!
    {"id": 7, "email": "user7@yandex.ru", "age": 19}
]


def validate_user(user, seen_ids):
    # 1. Проверка Email
    email = user.get('email') # Берем email
    if not isinstance(email, str): # Если это не строка
        return "Email не строка"
    if not email: # Если строка пустая
        return "Email пустой"
    if "@" not in email: # Если нет собачки
        return "Email без @"
    # мой первый вариант проверки(возможно не правильный, из за того что будет проверятся полностью, а не только конец)
    # if '.com' not in email or '.ru' not in email:
    #     return 'Недопутимый домен'
    if not email.endswith(('.ru' , '.com')):
        return 'Недопустимый домен'
        
    # 2. Проверка Возраста
    age = user.get('age')
    if not isinstance(age, int):
        return 'Возраст записан не числом'
    if age < 18:
        return 'Пользователь моложе 18 лет'
    # ... здесь ты пишешь проверку по аналогии: это int? он больше или равен 18?
    
    # 3. Проверка ID
    user_id = user.get('id')
    if not isinstance(user_id, int):
        return 'ID записан не числом'
    if user_id <= 0:
        return 'ID равен или меньше нуля, попробуйте заново'
    if user_id in seen_ids:
        return "Дубликат ID"
    seen_ids.add(user_id)

    # Если дошли сюда, значит все проверки пройдены
    return None 


def run_pipeline(users):
    seen_ids = set()
    valid_user = []
    invalid_user = []
    for user in users:
        error = validate_user(user, seen_ids)
        if error is None:
            valid_user.append(user)
        else:
            invalid_user.append({'user': user, 'error': error})

    return {'valid': valid_user, 'invalid': invalid_user}

result = run_pipeline(users)
print(result)


# 1. Считаем причины
error_counts = {}
for item in result["invalid"]:
    reason = item["error"]
    if reason in error_counts:
        error_counts[reason] += 1
    else:
        error_counts[reason] = 1
    # ... паттерн счётчика dict (if in / += 1 / else = 1)

# 2. Печатаем отчёт
print("=== Отчёт ===")
print(f"Всего: {len(users)}")
print(f"Валидных: {len(result['valid'])}")
print(f"Невалидных: {len(result['invalid'])}")
print("Причины:")
for reason, cnt in error_counts.items():
    print(f"  - {reason}: {cnt}")


conn_string = "host=localhost port=5432 dbname=learning_db user=postgres password=PyPostSq1"

with psycopg.connect(conn_string) as conn:
    with conn.cursor() as cur:
        cur.execute("""
                CREATE TABLE IF NOT EXISTS clean_users ( 
                db_id SERIAL PRIMARY KEY,  
                user_id INTEGER, 
                email VARCHAR(100),  
                age INTEGER 
                );
            """)

        cur.execute("""
                CREATE TABLE IF NOT EXISTS rejected_users( 
                db_id SERIAL PRIMARY KEY, 
                raw_user TEXT,
                error_reason VARCHAR(100)
                );
            """)

        print('Таблицы успешно созданы!')

        for user in result['valid']:
            cur.execute("INSERT INTO clean_users (user_id, email, age) VALUES (%s, %s, %s);",
                        (user['id'], user['email'], user['age']))

        
        for item in result['invalid']:
            cur.execute("INSERT INTO rejected_users (raw_user, error_reason) VALUES (%s, %s);",
                        (str(item['user']), str(item['error']))) 

        print("Данные успешно загружены в базу!")