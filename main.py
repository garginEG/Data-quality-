import psycopg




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


def validate_user(user, seen_ids):
    # 1. Проверка Email
    email = user.get('email') # Берем email
    if not isinstance(email, str): # Если это не строка
        return "Email не строка"
    if not email: # Если строка пустая
        return "Email пустой"
    if "@" not in email: # Если нет собачки
        return "Email без @"
    if not email.endswith(('.ru' , '.com')):
        return 'Недопустимый домен'
        
    # 2. Проверка Возраста
    age = user.get('age')
    if not isinstance(age, int):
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
            CREATE TABLE IF NOT EXISTS orders (
            order_id SERIAL PRIMARY KEY,
            user_id INTEGER,
            product_name VARCHAR(100),
            price INTEGER
            );
        """)

        cur.execute("""
                CREATE TABLE IF NOT EXISTS clean_users ( 
                db_id SERIAL PRIMARY KEY,  
                user_id INTEGER, 
                email VARCHAR(100),  
                age INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)

        cur.execute("""
                CREATE TABLE IF NOT EXISTS rejected_users( 
                db_id SERIAL PRIMARY KEY, 
                raw_user TEXT,
                error_reason VARCHAR(100),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)

        print('Таблицы успешно созданы!')

        cur.execute("TRUNCATE clean_users , rejected_users, orders RESTART IDENTITY;")


        valid_data = []
        for user in result['valid']:
            valid_data.append((user['id'], user['email'], user['age'])) 

        cur.executemany(
            "INSERT INTO clean_users (user_id, email, age) VALUES (%s, %s, %s);", 
            valid_data
        )

        invalid_data = []
        for item in result["invalid"]:
            invalid_data.append((str(item['user']), str(item['error'])))

        cur.executemany(
            'INSERT INTO rejected_users (raw_user ,  error_reason) VALUES (%s, %s)',
            invalid_data
        )
        
        print("Данные успешно загружены в базу!")

        cur.executemany(
            'INSERT INTO orders (user_id, product_name, price) VALUES (%s, %s, %s);',
            orders_data
        )

        cur.execute("""
            SELECT clean_users.email, orders.product_name, orders.price
            FROM clean_users
            JOIN orders ON clean_users.user_id = orders.user_id;    
        """)

        print('РЕЗУЛЬТАТ JOIN')
        result_join = cur.fetchall()
        for row in result_join:
            print(row)

        cur.execute("""
            SELECT clean_users.email, orders.product_name, orders.price
            FROM clean_users
            LEFT JOIN orders ON clean_users.user_id = orders.user_id;  
        """)

        print('РЕЗУЛЬТАТ LEFT JOIN')
        result_left_join = cur.fetchall()
        for rows in result_left_join:
            print(rows)

        cur.execute("""
            SELECT clean_users.email, orders.product_name, orders.price
            FROM clean_users
            RIGHT JOIN orders ON clean_users.user_id = orders.user_id;  
        """)
        
        print('РЕЗУЛЬТАТ RIGHT JOIN')
        result_right_join = cur.fetchall()
        for rowsR in result_right_join:
            print(rowsR)

        cur.execute('''
            SELECT user_id, COUNT(order_id), SUM(price)
            FROM orders
            GROUP BY user_id
            HAVING COUNT(order_id) > 1
        ''')
        print('Суммы заказов пользователей')
        result_order_users = cur.fetchall()
        for row_order in result_order_users:
            print(row_order)