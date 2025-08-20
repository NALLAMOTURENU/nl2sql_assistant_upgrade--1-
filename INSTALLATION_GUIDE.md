# Installation & Setup Guide

## Prerequisites

- Python 3.8 or higher
- OpenAI API key
- Database access (for the databases you want to connect to)

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Environment Configuration

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

### 3. Run the Application

```bash
streamlit run app.py
```

The application will be available at `http://localhost:8501`

## Database-Specific Setup

### SQLite
No additional setup required. SQLite databases can be created on-the-fly.

### PostgreSQL
```bash
pip install psycopg2-binary
```
Connection string: `postgresql+psycopg2://user:password@host:5432/database`

### MySQL
```bash
pip install pymysql
```
Connection string: `mysql+pymysql://user:password@host:3306/database`

### DuckDB
```bash
pip install duckdb duckdb-engine
```
Connection string: `duckdb:///path/to/database.duckdb`

### Snowflake
```bash
pip install snowflake-sqlalchemy snowflake-connector-python
```
Connection string: `snowflake://user:password@account/database/schema?warehouse=wh&role=role`

### BigQuery
```bash
pip install sqlalchemy-bigquery google-cloud-bigquery
```
Connection string: `bigquery://project_id/dataset_id`

### Other Databases
Refer to the `requirements.txt` file for the complete list of database drivers.

## Configuration

### Database Connection
1. Select your database type from the dropdown in the sidebar
2. Enter your connection string in the Database URL field
3. Click "Connect to Database"

### Features
- **Schema Exploration**: Browse tables and view sample data
- **Query History**: Access previous queries with copy/re-run options
- **Multi-Database**: Switch between different database types easily

## Troubleshooting

### Common Issues

1. **OpenAI API Key Error**
   - Ensure your API key is correctly set in the `.env` file
   - Verify the API key has sufficient credits

2. **Database Connection Failed**
   - Check your connection string format
   - Verify database credentials and network access
   - Ensure the required database driver is installed

3. **Import Errors**
   - Run `pip install -r requirements.txt` to install all dependencies
   - Check Python version compatibility

### Database-Specific Issues

**PostgreSQL**: Ensure the server is running and accessible
**MySQL**: Check if the MySQL service is active
**Snowflake**: Verify account identifier and warehouse settings
**BigQuery**: Ensure proper authentication and project permissions

## Production Deployment

### Using Docker (Recommended)

```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Environment Variables for Production

```env
OPENAI_API_KEY=your_production_api_key
STREAMLIT_SERVER_PORT=8501
STREAMLIT_SERVER_ADDRESS=0.0.0.0
```

### Security Considerations

1. **API Key Security**: Never commit API keys to version control
2. **Database Credentials**: Use environment variables for sensitive data
3. **Network Security**: Ensure database connections use SSL/TLS when possible
4. **Access Control**: Implement proper authentication for production use

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Verify your database connection string format
3. Ensure all dependencies are properly installed
4. Check the application logs for detailed error messages

