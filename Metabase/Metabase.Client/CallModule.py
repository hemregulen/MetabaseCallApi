import jwt
import requests
import json
import psycopg2
from psycopg2 import sql
import uuid

from datetime import datetime, date, timedelta
from MetabaseClient import MetabaseClient


class CallModule:

    def __init__(self, db_host, db_name, db_user, db_password, db_port=5432):
        self.db_host = db_host
        self.db_name = db_name
        self.db_user = db_user
        self.db_password = db_password
        self.db_port = db_port
        self.connection = None

    def connect_db(self):
        """Establish connection to PostgreSQL database"""
        try:
            self.connection = psycopg2.connect(
                host=self.db_host,
                database=self.db_name,
                user=self.db_user,
                password=self.db_password,
                port=self.db_port
            )
            print("Database connection established successfully")
            return True
        except (Exception, psycopg2.DatabaseError) as error:
            print(f"Error connecting to database: {error}")
            return False

    def close_db(self):
        """Close the database connection"""
        if self.connection:
            self.connection.close()
            print("Database connection closed")

    def execute_delete_query(self, table_name, where_clause, params=None):
        """
        Execute a DELETE query on PostgreSQL database
        
        Args:
            table_name: Name of the table to delete from
            where_clause: WHERE clause for the delete (without 'WHERE' keyword)
            params: Parameters for the WHERE clause (tuple)
        
        Returns:
            Number of rows deleted or None if failed
        """
        if not self.connection:
            print("No database connection. Call connect_db() first.")
            return None
            
        try:
            cursor = self.connection.cursor()
            # Use sql.Identifier to safely quote table name and prevent SQL injection
            delete_query = sql.SQL("DELETE FROM {} WHERE {}").format(
                sql.Identifier(table_name),
                sql.SQL(where_clause)
            )
            
            if params:
                cursor.execute(delete_query, params)
            else:
                cursor.execute(delete_query)
            
            rows_deleted = cursor.rowcount
            self.connection.commit()
            cursor.close()
            
            print(f"Successfully deleted {rows_deleted} rows from {table_name}")
            return rows_deleted
            
        except (Exception, psycopg2.DatabaseError) as error:
            print(f"Error executing delete query: {error}")
            if self.connection:
                self.connection.rollback()
            return None

    def execute(self, metabase_url, metabase_username, metabase_password, question_id, start_date, end_date):
        """
        Execute Metabase query and process results
        
        Args:
            metabase_url: URL of Metabase instance
            metabase_username: Metabase username
            metabase_password: Metabase password
            question_id: ID of the Metabase question/card
            start_date: Start date for query
            end_date: End date for query
        """
        m_client = MetabaseClient(metabase_url=metabase_url, username=metabase_username, password=metabase_password)
        e = m_client.call_metabase_api(str(question_id), start_date, end_date)
        jsondata = json.loads(e.text)
        
        try:
            for value in jsondata:
                try:
                    print(value[0])
                except (Exception, IndexError) as error:
                    print(f"Failed to process data: {error}")
        except (Exception, TypeError) as error:
            print(f"Failed to process results: {error}")
