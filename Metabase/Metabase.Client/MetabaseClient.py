import requests
import json


class MetabaseClient:
    """
    Client for interacting with Metabase API.
    
    This client handles authentication and provides methods to query Metabase cards/questions.
    """
    
    def __init__(self, metabase_url, username, password):
        """
        Initialize MetabaseClient.
        
        Args:
            metabase_url: Base URL of the Metabase instance (e.g., 'https://metabase.example.com')
            username: Metabase username
            password: Metabase password
        """
        self.metabase_url = metabase_url
        self.username = username
        self.password = password
        self.metabase_session = None


    def has_login(self):
        return self.metabase_session

    def get_metabase_session(self):
        headers = {
            'Content-Type': 'application/json',
        }

        data = json.dumps({"username": self.username, "password": self.password})
        response = requests.post(f'{self.metabase_url}/api/session', headers=headers, data=data)
        
        if response.status_code != 200:
            raise Exception(f"Authentication failed: {response.status_code} - {response.text}")
        
        msg = json.loads(response.text)
        if 'id' not in msg:
            raise Exception("Authentication response missing session ID")
            
        return msg['id']

    def login(self, refresh_session=False):
        if refresh_session:
            self.metabase_session = None

        if not self.has_login():
            self.metabase_session = self.get_metabase_session()

    def call_metabase_api(self, question_id, start_date="", end_date="", params=None):
        """
        Call Metabase API to execute a question/card with optional date parameters.
        
        Args:
            question_id: The ID of the Metabase card/question
            start_date: Start date in YYYY-MM-DD format
            end_date: End date in YYYY-MM-DD format
            params: Optional list of additional parameters
            
        Returns:
            Response object from the API call
        """
        if params is None:
            params = []
            
        self.login()
        headers = {
            "Content-Type": "application/json",
            "X-Metabase-Session": self.metabase_session,
        }
        
        # Build parameters array
        parameters = []
        if start_date:
            parameters.append({
                "type": "date/single",
                "target": ["variable", ["template_tag", "start_date"]],
                "value": start_date
            })
        if end_date:
            parameters.append({
                "type": "date/single",
                "target": ["variable", ["template_tag", "end_date"]],
                "value": end_date
            })
        parameters.extend(params)
        
        # Build URI
        uri = f'{self.metabase_url}/api/card/{question_id}/query/json'
        if parameters:
            uri += f'?parameters={json.dumps(parameters)}'
        
        response = requests.post(uri, headers=headers)
        
        # Handle session expiration
        if response.status_code == 401 and 'Unauthenticated' in response.text:
            self.login(refresh_session=True)
            # Update headers with new session token
            headers["X-Metabase-Session"] = self.metabase_session
            response = requests.post(uri, headers=headers)
            
        return response