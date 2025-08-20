# Natural Language to SQL Assistant - Multi-Database Edition

A powerful Streamlit application that converts natural language queries into executable SQL statements across multiple database platforms using OpenAI's GPT models and LangChain.

## 🚀 Features

### Multi-Database Support
- **Relational Databases**: PostgreSQL, MySQL, MariaDB, SQLite, SQL Server, Oracle
- **Cloud/Big Data**: Snowflake, BigQuery, Redshift, DuckDB, ClickHouse
- **Dynamic Connection**: Easy switching between database types with pre-configured templates

### Advanced UI
- **Modern Dark Theme**: Professional interface matching industry standards
- **Responsive Design**: Full-width layout optimized for all screen sizes
- **Interactive Schema Browser**: Explore tables and view sample data
- **Real-time Status**: Connection status, query count, and success rate indicators

### Enhanced Query Management
- **Smart History**: Persistent query history with timestamps
- **Copy & Re-run**: One-click SQL copying and query re-execution
- **Error Tracking**: Clear display of failed queries with detailed error messages
- **Console Output**: Professional SQL display with syntax highlighting

## 🛠️ Quick Start

### Installation
```bash
pip install -r requirements.txt
```

### Configuration
Create a `.env` file:
```env
OPENAI_API_KEY=your_openai_api_key_here
```

### Run Application
```bash
streamlit run app.py
```

## 📊 Supported Database Examples

### SQLite
```
sqlite:///path/to/database.db
```

### PostgreSQL
```
postgresql+psycopg2://user:password@host:5432/database
```

### MySQL
```
mysql+pymysql://user:password@host:3306/database
```

### DuckDB
```
duckdb:///path/to/database.duckdb
```

### Snowflake
```
snowflake://user:password@account/database/schema?warehouse=wh&role=role
```

## 🎯 Example Queries

- "Count new customers who joined last month"
- "What is the male to female customer ratio?"
- "Show total sales for each month in 2023"
- "Which products are most frequently purchased together?"
- "Find orders placed by customers in Mumbai"

## 🏗️ Architecture

### Core Components
- **`app.py`**: Main Streamlit application with UI
- **`db_manager.py`**: Database connection and schema management
- **`requirements.txt`**: Complete dependency list for all supported databases

### Database Schema
The application works with any database schema. Example schema included:
- **customers**: customer_id, registration_date, city, gender
- **orders**: order_id, customer_id, order_date, total_amount, status
- **order_items**: item_id, order_id, product_name, quantity, unit_price

## 🔧 Advanced Features

### Schema Exploration
- Interactive table selection
- Detailed column information
- Sample data preview (5 rows)
- Automatic schema detection

### Query History
- Last 5 queries with timestamps
- Copy SQL functionality
- Re-run previous queries
- Error tracking and display

### Multi-Database Templates
Pre-configured connection strings for:
- All major relational databases
- Cloud data warehouses
- In-memory and file-based databases

## 📈 Production Ready

### Security
- Environment variable configuration
- Secure API key management
- Database credential protection

### Performance
- Optimized database connections
- Efficient query execution
- Responsive UI components

### Scalability
- Modular architecture
- Easy database addition
- Extensible design patterns

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Add support for new databases
4. Submit a pull request

## 📄 License

This project demonstrates practical AI integration with database systems for natural language query processing.

---

**Powered by OpenAI GPT-3.5 & LangChain | Built with ❤️ using Streamlit**

