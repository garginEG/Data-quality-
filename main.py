
from validation import users, orders_data, run_pipeline
from database import load_to_database


result = run_pipeline(users)
error_counts = {}
for item in result["invalid"]:
    reason = item["error"]
    if reason in error_counts:
        error_counts[reason] += 1
    else:
        error_counts[reason] = 1
    

print("=== Отчёт ===")
print(f"Всего: {len(users)}")
print(f"Валидных: {len(result['valid'])}")
print(f"Невалидных: {len(result['invalid'])}")
print("Причины:")
for reason, cnt in error_counts.items():
    print(f"  - {reason}: {cnt}")


valid_data = []
for user in result['valid']:
    valid_data.append((user['id'], user['email'], user['age'])) 

invalid_data = []
for item in result['invalid']:
    invalid_data.append((str(item['user']), str(item['error'])))

load_to_database(valid_data, invalid_data, orders_data)

print("Готово!")

