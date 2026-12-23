import os

from dotenv import load_dotenv

load_dotenv()
conn_string = os.environ.get('DB_CONNECTION')
