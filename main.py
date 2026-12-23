import logging

from database import load_to_database
from validation import orders_data, run_pipeline, users

logging.basicConfig(level=logging.INFO, format='%(levelname)s | %(asctime)s | %(lineno)s | %(name)s | %(message)s')
logger = logging.getLogger(__name__)

result = run_pipeline(users)
error_counts = {}
for item in result["invalid"]:
    reason = item["error"]
    if reason in error_counts:
        error_counts[reason] += 1
    else:
        error_counts[reason] = 1
    

logger.info("=== Отчёт ===")  
logger.info(f"Всего: {len(users)}")
logger.info(f"Валидных: {len(result['valid'])}")
logger.info(f"Невалидных: {len(result['invalid'])}")
logger.info("Причины:")
for reason, cnt in error_counts.items():
    logger.info(f"  - {reason}: {cnt}")


valid_data = []
for user in result['valid']:
    valid_data.append((user['id'], user['email'], user['age'])) 

invalid_data = []
for item in result['invalid']:
    invalid_data.append((str(item['user']), str(item['error'])))

load_to_database(valid_data, invalid_data, orders_data)

logger.info("Готово!")

