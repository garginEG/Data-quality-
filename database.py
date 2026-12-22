import psycopg
import logging
from config import conn_string 


logger = logging.getLogger(__name__)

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

            logger.info('Таблицы успешно созданы!')

            cur.execute("TRUNCATE clean_users , rejected_users, orders RESTART IDENTITY;")

            cur.executemany(
                "INSERT INTO clean_users (user_id, email, age) VALUES (%s, %s, %s);", 
                valid_data
            )

            cur.executemany(
                'INSERT INTO rejected_users (raw_user ,  error_reason) VALUES (%s, %s)',
                invalid_data
            )
            
            logger.info("Данные успешно загружены в базу!")

            cur.executemany(
                'INSERT INTO orders (user_id, product_name, price) VALUES (%s, %s, %s);',
                orders_data
            )

            cur.execute("""
                SELECT clean_users.email, orders.product_name, orders.price
                FROM clean_users
                JOIN orders ON clean_users.user_id = orders.user_id;    
            """)

            logger.info('РЕЗУЛЬТАТ JOIN')
            result_join = cur.fetchall()
            for row in result_join:
                logger.info(row)

            cur.execute("""
                SELECT clean_users.email, orders.product_name, orders.price
                FROM clean_users
                LEFT JOIN orders ON clean_users.user_id = orders.user_id;  
            """)

            logger.info('РЕЗУЛЬТАТ LEFT JOIN')
            result_left_join = cur.fetchall()
            for rows in result_left_join:
                logger.info(rows)

            cur.execute("""
                SELECT clean_users.email, orders.product_name, orders.price
                FROM clean_users
                RIGHT JOIN orders ON clean_users.user_id = orders.user_id;  
            """)
            
            logger.info('РЕЗУЛЬТАТ RIGHT JOIN')
            result_right_join = cur.fetchall()
            for rowsR in result_right_join:
                logger.info(rowsR)

            cur.execute('''
                SELECT
                    user_id,
                    product_name,
                    price,
                    SUM(price) OVER (PARTITION BY user_id) as total_user_spend
                FROM orders
            ''')

            logger.info("\n--- Оконная функция (сумма по каждому заказу) ---")
            result_window = cur.fetchall()
            for rows in result_window:
                logger.info(rows)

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
            logger.info('Кто покупал ноутбук:')
            for row in result_laptop:
                logger.info(row)