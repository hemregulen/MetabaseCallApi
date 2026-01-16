import jwt
import json
import requests
import psycopg2
import datetime

from datetime import datetime
from CallModule import CallModule


# Example usage:
# Initialize CallModule with database credentials
# call_module = CallModule(
#     db_host="localhost",
#     db_name="your_database",
#     db_user="your_user",
#     db_password="your_password",
#     db_port=5432
# )

# Connect to database
# call_module.connect_db()

# Execute a delete query
# Example: Delete records older than a specific date
# rows_deleted = call_module.execute_delete_query(
#     table_name="your_table",
#     where_clause="created_at < %s",
#     params=("2020-01-01",)
# )

# Example: Delete by ID
# rows_deleted = call_module.execute_delete_query(
#     table_name="your_table",
#     where_clause="id = %s",
#     params=(123,)
# )

# Close database connection
# call_module.close_db()

# Execute Metabase query (if needed)
# call_module.execute(
#     metabase_url="http://your-metabase-url",
#     metabase_username="your_username",
#     metabase_password="your_password",
#     question_id=281,
#     start_date="2020-09-30",
#     end_date="2020-09-30"
# )