# Inside util.py
import mysql.connector
import psycopg2 

def load_db_details(env):
    if env == 'dev':
        return {
            'source': {
                'host': 'localhost',  # Use 'mysql_source' if running script inside Docker too
                'user': 'root',
                'password': 'haris',
                'database': 'hr',
                'port': 3306
            },
            'target': {
                'host': 'localhost',  # Use 'postgres_target' if running script inside Docker too
                'user': 'postgres',
                'password': '12345',
                'database': 'hr_analytics',
                'port': 5432
            }
        }
    return None

def get_connection(db_details):
    """
    Establishes and returns a connection to the MySQL database.
    """
    try:
        connection = mysql.connector.connect(
            host=db_details['host'],
            user=db_details['user'],
            password=db_details['password'],
            database=db_details['database'],
            port=db_details['port']
        )
        return connection  
        
    except mysql.connector.Error as err:
        print(f"Failed to connect to database in util.py: {err}")
        return None

def get_tables(path):
    """
    Returns the target list of tables to look up.
    """
    return {'table_name': ['departments', 'customers']}


def get_mysql_connection(config):
    try:
        return mysql.connector.connect(**config)
    except Exception as e:
        print(f"MySQL Connection Error: {e}")
        return None

def get_postgres_connection(config):
    try:
        return psycopg2.connect(**config)
    except Exception as e:
        print(f"PostgreSQL Connection Error: {e}")
        return None