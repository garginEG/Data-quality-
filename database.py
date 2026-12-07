import psycopg
from config import conn_string 

def load_to_database(valid_data, invalid_data, orders_data):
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

            cur.executemany(
                "INSERT INTO clean_users (user_id, email, age) VALUES (%s, %s, %s);", 
                valid_data
            )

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
                SELECT
                    user_id,
                    product_name,
                    price,
                    SUM(price) OVER (PARTITION BY user_id) as total_user_spend
                FROM orders
            ''')

            print("\n--- Оконная функция (сумма по каждому заказу) ---")
            result_window = cur.fetchall()
            for rows in result_window:
                print(rows)

            cur.execute('''
            WITH time_user AS (
            SELECT user_id
            FROM orders
            WHERE product_name = 'Ноутбук'
            )

            SELECT email
            FROM clean_users
            WHERE user_id IN (SELECT user_id FROM time_user)
            ''')

            result_laptop = cur.fetchall()
            print('Кто покупал ноутбук:')
            for row in result_laptop:
                print(row)