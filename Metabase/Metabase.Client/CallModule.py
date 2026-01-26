import json
import psycopg2
from MetabaseClient import MetabaseClient


class CallModule:
    """
    Module for calling Metabase API and processing results.
    """

    def __init__(self, metabase_url, metabase_username, metabase_password, db_connection=None):
        """
        Initialize CallModule with Metabase credentials and optional database connection.
        
        Args:
            metabase_url: URL of the Metabase instance
            metabase_username: Metabase username
            metabase_password: Metabase password
            db_connection: Optional database connection for data processing
        """
        self.metabase_url = metabase_url
        self.metabase_username = metabase_username
        self.metabase_password = metabase_password
        self.db_connection = db_connection

    def execute(self, question_id, start_date, end_date):
        """
        Execute a Metabase question and process the results.
        
        Args:
            question_id: The ID of the Metabase card/question to execute
            start_date: Start date in YYYY-MM-DD format
            end_date: End date in YYYY-MM-DD format
            
        Returns:
            List of results from the Metabase query
        """
        m_client = MetabaseClient(
            metabase_url=self.metabase_url,
            username=self.metabase_username,
            password=self.metabase_password
        )
        
        response = m_client.call_metabase_api(question_id, start_date, end_date)
        
        if response.status_code != 200:
            print(f"API call failed with status code: {response.status_code}")
            print(f"Response: {response.text}")
            return []
        
        try:
            jsondata = json.loads(response.text)
            results = []
            
            for value in jsondata:
                try:
                    print(value[0])
                    results.append(value)
                except (Exception, psycopg2.DatabaseError) as error:
                    if self.db_connection:
                        print(f"Failed to process data: {value[0]}, Error: {error}")
                    else:
                        print(f"Error processing value: {error}")
                        
            return results
            
        except (Exception, psycopg2.DatabaseError) as error:
            if self.db_connection:
                print(f"Failed to process response: {error}")
            else:
                print(f"Error: {error}")
            return []
