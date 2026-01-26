# Metabase Call API

A Python client library for interacting with Metabase API. This library provides an easy-to-use interface for authenticating with Metabase and executing queries/questions programmatically.

## Features

- 🔐 Automatic authentication and session management
- 🔄 Session refresh on expiration
- 📊 Execute Metabase cards/questions with parameters
- 📅 Support for date range parameters
- 🛠️ Easy-to-use API with minimal configuration

## Installation

### Prerequisites

- Python 3.6 or higher
- pip package manager

### Dependencies

Install the required dependencies:

```bash
pip install requests psycopg2-binary
```

Or create a `requirements.txt` file:

```txt
requests>=2.25.0
psycopg2-binary>=2.8.6
```

Then install:

```bash
pip install -r requirements.txt
```

## Quick Start

### Basic Usage

```python
from MetabaseClient import MetabaseClient

# Initialize the client
client = MetabaseClient(
    metabase_url='https://your-metabase-instance.com',
    username='your-username',
    password='your-password'
)

# Execute a question/card
response = client.call_metabase_api(
    question_id=281,
    start_date='2020-09-30',
    end_date='2020-09-30'
)

# Process the response
if response.status_code == 200:
    import json
    data = json.loads(response.text)
    print(f"Retrieved {len(data)} records")
```

### Using CallModule for Advanced Processing

```python
from CallModule import CallModule

# Initialize the module
module = CallModule(
    metabase_url='https://your-metabase-instance.com',
    metabase_username='your-username',
    metabase_password='your-password'
)

# Execute and process results
results = module.execute(
    question_id=281,
    start_date='2020-09-30',
    end_date='2020-09-30'
)

print(f"Processed {len(results)} results")
```

### Using Environment Variables

For better security, use environment variables for credentials:

```python
import os
from CallModule import CallModule

module = CallModule(
    metabase_url=os.environ.get('METABASE_URL'),
    metabase_username=os.environ.get('METABASE_USERNAME'),
    metabase_password=os.environ.get('METABASE_PASSWORD')
)
```

Set environment variables in your shell:

```bash
export METABASE_URL='https://your-metabase-instance.com'
export METABASE_USERNAME='your-username'
export METABASE_PASSWORD='your-password'
```

## Configuration

### MetabaseClient Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `metabase_url` | str | Yes | Base URL of your Metabase instance |
| `username` | str | Yes | Metabase username |
| `password` | str | Yes | Metabase password |

### call_metabase_api Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `question_id` | int/str | Yes | - | ID of the Metabase card/question to execute |
| `start_date` | str | No | "" | Start date in YYYY-MM-DD format |
| `end_date` | str | No | "" | End date in YYYY-MM-DD format |
| `params` | list | No | None | Additional parameters for the query |

## API Reference

### MetabaseClient

#### `__init__(metabase_url, username, password)`

Initialize a new Metabase client.

#### `login(refresh_session=False)`

Authenticate with Metabase and obtain a session token. Automatically called by `call_metabase_api()`.

#### `call_metabase_api(question_id, start_date="", end_date="", params=None)`

Execute a Metabase question/card and return the results.

**Returns:** `requests.Response` object

**Example:**

```python
response = client.call_metabase_api(
    question_id=123,
    start_date='2024-01-01',
    end_date='2024-01-31'
)
```

### CallModule

#### `__init__(metabase_url, metabase_username, metabase_password, db_connection=None)`

Initialize the CallModule with Metabase credentials.

#### `execute(question_id, start_date, end_date)`

Execute a Metabase question and process the results.

**Returns:** List of results from the Metabase query

## Examples

### Example 1: Simple Query

```python
from MetabaseClient import MetabaseClient
import json

client = MetabaseClient(
    metabase_url='https://metabase.example.com',
    username='user@example.com',
    password='secure_password'
)

response = client.call_metabase_api(question_id=42)
data = json.loads(response.text)

for row in data:
    print(row)
```

### Example 2: Query with Date Range

```python
from CallModule import CallModule
from datetime import datetime, timedelta

# Calculate date range for last 7 days
end_date = datetime.now().strftime('%Y-%m-%d')
start_date = (datetime.now() - timedelta(days=7)).strftime('%Y-%m-%d')

module = CallModule(
    metabase_url='https://metabase.example.com',
    metabase_username='user@example.com',
    metabase_password='secure_password'
)

results = module.execute(
    question_id=42,
    start_date=start_date,
    end_date=end_date
)

print(f"Retrieved {len(results)} records for the last 7 days")
```

### Example 3: Error Handling

```python
from MetabaseClient import MetabaseClient
import json

client = MetabaseClient(
    metabase_url='https://metabase.example.com',
    username='user@example.com',
    password='secure_password'
)

try:
    response = client.call_metabase_api(question_id=42)
    
    if response.status_code == 200:
        data = json.loads(response.text)
        print(f"Success! Retrieved {len(data)} records")
    else:
        print(f"Error: {response.status_code}")
        print(f"Message: {response.text}")
        
except Exception as e:
    print(f"An error occurred: {e}")
```

## Project Structure

```
MetabaseCallApi/
├── Metabase/
│   ├── Metabase.Client/
│   │   ├── MetabaseClient.py    # Core client for Metabase API
│   │   ├── CallModule.py        # Module for processing API results
│   │   ├── main.py              # Example usage script
│   │   └── Metabase.Client.pyproj
│   └── Metabase.sln
├── .gitignore
└── README.md
```

## Development

### Running the Example

1. Update the configuration in `main.py` with your Metabase credentials
2. Run the script:

```bash
cd Metabase/Metabase.Client
python main.py
```

### Testing

Before using in production, test with a simple query:

```bash
python
>>> from MetabaseClient import MetabaseClient
>>> client = MetabaseClient('https://your-instance.com', 'user', 'pass')
>>> client.login()
>>> print(client.metabase_session)
```

## Security Best Practices

1. **Never commit credentials** to version control
2. **Use environment variables** for sensitive data
3. **Consider using a secrets manager** for production deployments
4. **Enable HTTPS** for all Metabase API calls
5. **Rotate passwords regularly**
6. **Use service accounts** with minimal necessary permissions

## Troubleshooting

### Common Issues

#### Authentication Fails

- Verify your Metabase URL is correct (include https://)
- Check username and password are correct
- Ensure your Metabase account is active

#### Session Expired

The client automatically refreshes expired sessions. If you see repeated authentication errors:

- Check network connectivity
- Verify Metabase instance is running
- Try manual login: `client.login(refresh_session=True)`

#### Question Not Found

- Verify the question/card ID exists in your Metabase instance
- Check you have permission to access the question
- Ensure the question is not archived

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is provided as-is for use with Metabase instances.

## Support

For issues and questions:
- Check the [Metabase API documentation](https://www.metabase.com/docs/latest/api-documentation.html)
- Review existing issues in this repository
- Open a new issue with details about your problem

## Changelog

### Version 1.0.0
- Initial release
- Basic authentication and session management
- Support for executing Metabase questions/cards
- Date range parameter support
- Automatic session refresh

## Acknowledgments

- Built for use with [Metabase](https://www.metabase.com/)
- Uses the Metabase REST API
