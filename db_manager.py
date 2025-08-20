from sqlalchemy import create_engine, inspect
from sqlalchemy.exc import SQLAlchemyError
from langchain_community.utilities import SQLDatabase
import pandas as pd

class DBManager:
    def __init__(self):
        self.engine = None
        self.db = None

    def connect_database(self, db_url: str):
        try:
            self.engine = create_engine(db_url)
            self.db = SQLDatabase(self.engine)
            return True, "Connected successfully!"
        except SQLAlchemyError as e:
            return False, f"Database connection failed: {str(e)}"
        except Exception as e:
            return False, f"An unexpected error occurred: {str(e)}"

    def get_table_names(self):
        if self.engine:
            return self.db.get_table_names()
        return []

    def get_table_info(self, table_names=None):
        if self.db:
            return self.db.get_table_info(table_names=table_names)
        return "No database connection."

    def get_sample_rows(self, table_name: str, limit: int = 5):
        if self.engine:
            try:
                with self.engine.connect() as connection:
                    query = f"SELECT * FROM {table_name} LIMIT {limit}"
                    df = pd.read_sql(query, connection)
                    return True, df
            except SQLAlchemyError as e:
                return False, f"Error fetching sample rows: {str(e)}"
        return False, "No database connection."

    def get_inspector(self):
        if self.engine:
            return inspect(self.engine)
        return None

COMMON_DB_TEMPLATES = {
    "PostgreSQL": "postgresql+psycopg2://user:password@host:5432/database",
    "MySQL": "mysql+pymysql://user:password@host:3306/database",
    "MariaDB": "mariadb+mariadbconnector://user:password@host:3306/database",
    "SQLite (File)": "sqlite:///path/to/database.db",
    "SQLite (In-Memory)": "sqlite:///:memory:",
    "SQL Server": "mssql+pyodbc://user:password@host:1433/database?driver=ODBC+Driver+17+for+SQL+Server",
    # "Oracle": "oracle+oracledb://user:password@host:1521/database",
    "Snowflake": "snowflake://user:password@account_identifier/database/schema?warehouse=warehouse_name&role=role_name",
    "BigQuery": "bigquery://project_id/dataset_id",
    "Redshift": "redshift+psycopg2://user:password@host:5439/database",
    "DuckDB (File)": "duckdb:///path/to/database.duckdb",
    "DuckDB (In-Memory)": "duckdb:///:memory:",
    "ClickHouse": "clickhouse+driver://user:password@host:8123/database",
    "DB2": "ibm_db_sa+pyodbc://user:password@host:port/database",
    "H2": "h2+jdbc://user:password@host:port/database", # Requires JayDeBeApi and JDBC driver
    "Dameng": "dm://user:password@host:port/database", # Requires dmPython and sqlalchemy_dm
    "Presto": "presto://user:password@host:port/catalog/schema", # Requires PyHive
    "OceanBase": "mysql+pymysql://user:password@host:port/database", # OceanBase is MySQL compatible
    "KingBase": "kingbase+psycopg2://user:password@host:port/database", # Requires kingbase-sqlalchemy
    "Informix": "informix+ibm_db_sa://user:password@host:port/database", # Requires ibm_db_sa
    "TiDB": "mysql+pymysql://user:password@host:port/database", # TiDB is MySQL compatible
    "Apache Doris": "mysql+pymysql://user:password@host:port/database", # Apache Doris is MySQL compatible
    "TDengine": "taos://user:password@host:port/database", # Requires taospy
    "Hive": "hive://user:password@host:port/database", # Requires PyHive
    "CockroachDB": "cockroachdb://user:password@host:port/database", # Requires sqlalchemy-cockroachdb
    "Elasticsearch": "elasticsearch://host:port/", # Requires elasticsearch-dbapi
    "StarRocks": "mysql+pymysql://user:password@host:port/database" # StarRocks is MySQL compatible
}

