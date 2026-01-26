"""
Example usage of MetabaseCallApi
"""
import os
from CallModule import CallModule


def main():
    # Configuration - Replace these with your actual values or use environment variables
    METABASE_URL = os.environ.get('METABASE_URL', 'https://your-metabase-instance.com')
    METABASE_USERNAME = os.environ.get('METABASE_USERNAME', 'your-username')
    METABASE_PASSWORD = os.environ.get('METABASE_PASSWORD', 'your-password')
    
    # Question/Card ID to query
    QUESTION_ID = 281
    START_DATE = "2020-09-30"
    END_DATE = "2020-09-30"
    
    # Initialize and execute
    call_module = CallModule(
        metabase_url=METABASE_URL,
        metabase_username=METABASE_USERNAME,
        metabase_password=METABASE_PASSWORD
    )
    
    results = call_module.execute(QUESTION_ID, START_DATE, END_DATE)
    print(f"Retrieved {len(results)} results from Metabase")


if __name__ == "__main__":
    main()