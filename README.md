# Metabase Call API

Python client for interacting with Metabase API and PostgreSQL database operations.

## Features

- Connect to Metabase API and execute queries
- PostgreSQL database connection management
- Execute DELETE queries with parameterized inputs
- Error handling and connection cleanup

## Installation

Install required dependencies:

```bash
pip install -r requirements.txt
```

## Requirements

- Python 3.6+
- psycopg2-binary
- requests
- PyJWT

## Usage

### PostgreSQL Delete Operations

The `CallModule` class provides functionality to execute DELETE queries on PostgreSQL databases.

#### Basic Usage

```python
from CallModule import CallModule

# Initialize with database credentials
call_module = CallModule(
    db_host="localhost",
    db_name="your_database",
    db_user="your_user",
    db_password="your_password",
    db_port=5432
)

# Connect to database
call_module.connect_db()

# Execute a DELETE query
rows_deleted = call_module.execute_delete_query(
    table_name="your_table",
    where_clause="id = %s",
    params=(123,)
)

print(f"Deleted {rows_deleted} rows")

# Close connection
call_module.close_db()
```

#### Delete Examples

**Delete by ID:**
```python
call_module.execute_delete_query(
    table_name="users",
    where_clause="id = %s",
    params=(123,)
)
```

**Delete by date range:**
```python
call_module.execute_delete_query(
    table_name="logs",
    where_clause="created_at < %s",
    params=("2020-01-01",)
)
```

**Delete with multiple conditions:**
```python
call_module.execute_delete_query(
    table_name="orders",
    where_clause="status = %s AND created_at < %s",
    params=("cancelled", "2020-01-01")
)
```

### Metabase API Integration

Execute Metabase queries:

```python
call_module.execute(
    metabase_url="http://your-metabase-url",
    metabase_username="your_username",
    metabase_password="your_password",
    question_id=281,
    start_date="2020-09-30",
    end_date="2020-09-30"
)
```

## Security Notes

- Always use parameterized queries (as shown in examples) to prevent SQL injection
- Never concatenate user input directly into SQL queries
- Store database credentials securely (use environment variables)
- Always close database connections after use

## Error Handling

The module includes comprehensive error handling:

```python
# Connection errors are caught and reported
if call_module.connect_db():
    print("Connected successfully")
else:
    print("Connection failed")

# Query errors are caught and rolled back
rows_deleted = call_module.execute_delete_query(...)
if rows_deleted is None:
    print("Query failed")
```

## Example Script

See `example_usage.py` for complete examples of how to use the delete functionality.

## License

This project is open source.
