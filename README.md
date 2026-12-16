# Data Quality Validator

[English](#english) | [Русский](#русский)

<a name="english"></a>
# 🇬🇧 English

A Python ETL project focused on data validation, data quality checks, and loading processed records into PostgreSQL.

The project demonstrates how raw data can be validated, separated into clean and rejected records, stored in a relational database, and analyzed using SQL.

## Features

### Data Validation

The pipeline processes user records and performs data quality checks:

- **Email validation**
  - Checks that the email is a non-empty string.
  - Checks for the presence of `@`.
  - Supports `.ru` and `.com` domain endings.
- **Age validation**
  - Applies an age requirement.
  - The current validation condition needs correction.
- **ID validation**
  - Checks positive integer IDs.
  - Detects duplicate IDs in the processed dataset.

### ETL Pipeline

The application separates records into two groups:

- Valid records.
- Rejected records with validation error information.

Processed records are loaded into PostgreSQL.

### SQL Analysis

The project includes examples of:

- `INNER JOIN`
- `LEFT JOIN`
- `RIGHT JOIN`
- Common Table Expressions (CTEs).
- Window functions.
- Aggregations using `SUM() OVER (PARTITION BY ...)`.

## Tech Stack

- **Python**
- **PostgreSQL**
- **Psycopg** — PostgreSQL database connectivity.
- **python-dotenv** — environment configuration.
- **SQL** — data querying and analysis.

## Pipeline Architecture

```text
Raw User Data
      |
      v
Data Validation
      |
      v
+-------------------+
|                   |
v                   v
Valid Records    Rejected Records
|                   |
+-------------------+
      |
      v
  PostgreSQL
      |
      v
  SQL Analysis
(JOINs, CTEs, Window Functions)
```

## Database Structure

The project uses three PostgreSQL tables:

| Table | Purpose |
|---|---|
| `clean_users` | Stores validated user records |
| `rejected_users` | Stores rejected records and validation errors |
| `orders` | Stores example order data |

## Project Structure

```text
Data-quality-/
├── config.py
├── database.py
├── main.py
├── validation.py
└── pandas_test.py
```

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/garginEG/Data-quality-.git
cd Data-quality-
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**

```powershell
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install "psycopg[binary]" python-dotenv
```

### 4. Configure PostgreSQL

Create a PostgreSQL database and configure the connection string.

Example `.env` configuration:

```env
DB_CONNECTION=postgresql://username:password@localhost:5432/database_name
```

Make sure the variable name matches the configuration used in `config.py`.

### 5. Run the pipeline

```bash
python main.py
```

The application creates the required tables, processes the sample dataset, loads the records, and executes SQL queries.

## Important Notes

- The project currently uses sample data defined in Python files.
- The database implementation truncates target tables before inserting new records.
- The age validation condition requires correction before the pipeline can be considered reliable.
- The database connection string should not be printed to application logs because it may contain credentials.

## Roadmap

- [ ] Fix and improve validation rules.
- [ ] Add automated tests with pytest.
- [ ] Separate sample data from business logic.
- [ ] Improve database transaction handling.
- [ ] Introduce safer data loading strategies.
- [ ] Add structured logging.
- [ ] Add Docker support.
- [ ] Introduce a reproducible ETL execution environment.

---

<a name="русский"></a>
# 🇷🇺 Русский

ETL-проект на Python, посвящённый валидации данных, проверкам качества и загрузке обработанных записей в PostgreSQL.

Проект демонстрирует обработку исходных данных, разделение валидных и отклонённых записей, сохранение информации в реляционной базе данных и последующий анализ с помощью SQL.

## Возможности

### Валидация данных

Пайплайн обрабатывает пользовательские записи и выполняет проверки качества данных:

- **Проверка email**
  - Проверяет, что email является непустой строкой.
  - Проверяет наличие символа `@`.
  - Поддерживает окончания домена `.ru` и `.com`.
- **Проверка возраста**
  - Предусмотрена проверка возрастного ограничения.
  - Текущее условие валидации требует исправления.
- **Проверка ID**
  - Проверяет положительные целочисленные идентификаторы.
  - Обнаруживает повторяющиеся ID в обрабатываемом наборе данных.

### ETL-процесс

Приложение разделяет записи на две группы:

- Валидные записи.
- Отклонённые записи с информацией об ошибках валидации.

Обработанные данные загружаются в PostgreSQL.

### SQL-анализ

В проекте представлены примеры использования:

- `INNER JOIN`
- `LEFT JOIN`
- `RIGHT JOIN`
- Common Table Expressions (CTE).
- Оконных функций.
- Агрегаций с помощью `SUM() OVER (PARTITION BY ...)`.

## Технологии

- **Python**
- **PostgreSQL**
- **Psycopg** — подключение к PostgreSQL.
- **python-dotenv** — конфигурация через переменные окружения.
- **SQL** — запросы и аналитическая обработка данных.

## Архитектура пайплайна

```text
Исходные данные пользователей
              |
              v
      Валидация данных
              |
              v
+---------------------------+
|                           |
v                           v
Валидные записи       Отклонённые записи
|                           |
+---------------------------+
              |
              v
          PostgreSQL
              |
              v
          SQL-анализ
   (JOIN, CTE, оконные функции)
```

## Структура базы данных

Проект использует три таблицы PostgreSQL:

| Таблица | Назначение |
|---|---|
| `clean_users` | Хранение валидных пользовательских записей |
| `rejected_users` | Хранение отклонённых записей и причин ошибок |
| `orders` | Хранение примеров данных о заказах |

## Структура проекта

```text
Data-quality-/
├── config.py
├── database.py
├── main.py
├── validation.py
└── pandas_test.py
```

## Запуск проекта

### 1. Клонирование репозитория

```bash
git clone https://github.com/garginEG/Data-quality-.git
cd Data-quality-
```

### 2. Создание виртуального окружения

```bash
python -m venv .venv
```

Активация:

**Windows:**

```powershell
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Установка зависимостей

```bash
pip install "psycopg[binary]" python-dotenv
```

### 4. Настройка PostgreSQL

Создай базу данных PostgreSQL и настрой строку подключения.

Пример конфигурации `.env`:

```env
DB_CONNECTION=postgresql://username:password@localhost:5432/database_name
```

Убедись, что название переменной соответствует тому, которое используется в `config.py`.

### 5. Запуск ETL-пайплайна

```bash
python main.py
```

Приложение создаёт необходимые таблицы, обрабатывает тестовый набор данных, загружает записи и выполняет SQL-запросы.

## Важные замечания

- В текущей версии используются тестовые данные, определённые непосредственно в Python-файлах.
- Перед загрузкой новых данных реализация базы данных очищает целевые таблицы.
- Условие проверки возраста необходимо исправить, прежде чем считать пайплайн надёжным.
- Строку подключения к базе данных не следует выводить в логи, поскольку она может содержать пароль.

## Планы развития

- [ ] Исправить и улучшить правила валидации.
- [ ] Добавить автоматические тесты с pytest.
- [ ] Отделить тестовые данные от бизнес-логики.
- [ ] Улучшить управление транзакциями.
- [ ] Реализовать более безопасные стратегии загрузки данных.
- [ ] Добавить структурированное логирование.
- [ ] Добавить поддержку Docker.
- [ ] Создать воспроизводимое окружение для запуска ETL-процесса.