"""
Example usage of CallModule with PostgreSQL delete functionality

This script demonstrates how to use the CallModule class to:
1. Connect to a PostgreSQL database
2. Execute DELETE queries with parameterized inputs
3. Properly handle errors and close connections
"""

from CallModule import CallModule


def example_delete_usage():
    """
    Example demonstrating PostgreSQL DELETE query execution
    """
    # Initialize CallModule with database credentials
    # Replace these with your actual database credentials
    call_module = CallModule(
        db_host="localhost",
        db_name="your_database",
        db_user="your_user",
        db_password="your_password",
        db_port=5432
    )
    
    # Connect to database
    if call_module.connect_db():
        print("Successfully connected to database")
        
        # Example 1: Delete records older than a specific date
        print("\nExample 1: Delete old records")
        rows_deleted = call_module.execute_delete_query(
            table_name="your_table",
            where_clause="created_at < %s",
            params=("2020-01-01",)
        )
        
        if rows_deleted is not None:
            print(f"Deleted {rows_deleted} old records")
        
        # Example 2: Delete by ID
        print("\nExample 2: Delete by ID")
        rows_deleted = call_module.execute_delete_query(
            table_name="your_table",
            where_clause="id = %s",
            params=(123,)
        )
        
        if rows_deleted is not None:
            print(f"Deleted {rows_deleted} records with ID 123")
        
        # Example 3: Delete with multiple conditions
        print("\nExample 3: Delete with multiple conditions")
        rows_deleted = call_module.execute_delete_query(
            table_name="your_table",
            where_clause="status = %s AND created_at < %s",
            params=("inactive", "2020-01-01")
        )
        
        if rows_deleted is not None:
            print(f"Deleted {rows_deleted} inactive records")
        
        # Close database connection
        call_module.close_db()
    else:
        print("Failed to connect to database")


def example_with_metabase():
    """
    Example combining Metabase API calls with database operations
    """
    call_module = CallModule(
        db_host="localhost",
        db_name="your_database",
        db_user="your_user",
        db_password="your_password",
        db_port=5432
    )
    
    # Connect to database
    call_module.connect_db()
    
    # Execute Metabase query to get data
    call_module.execute(
        metabase_url="http://your-metabase-url",
        metabase_username="your_username",
        metabase_password="your_password",
        question_id=281,
        start_date="2020-09-30",
        end_date="2020-09-30"
    )
    
    # Perform database operations based on Metabase results
    # (You would process the results and perform appropriate DELETE operations)
    
    # Close connection
    call_module.close_db()


if __name__ == "__main__":
    print("=" * 60)
    print("PostgreSQL DELETE Query Examples")
    print("=" * 60)
    print("\nNote: This is a demonstration script.")
    print("Update the database credentials before running.")
    print("\nUncomment the function calls below to run examples:")
    print("=" * 60)
    
    # Uncomment to run examples:
    # example_delete_usage()
    # example_with_metabase()
