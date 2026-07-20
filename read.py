# Inside c:\Users\PMLS\New folder\read.py

import mysql.connector
from typing import List, Tuple

def read_table(db_details: dict, table_name: str) -> Tuple[List[tuple], List[str]]:
    """
    Connects to the database, reads all records from the specified table,
    and returns the data along with the column names.
    """
    connection = None
    data = []
    column_names = []
    
    try:
        # 1. Connect to the source database
        connection = mysql.connector.connect(
            host=db_details['host'],
            user=db_details['user'],
            password=db_details['password'],
            database=db_details['database'],
            port=db_details['port']
        )
        
        cursor = connection.cursor()
        
        # 2. Execute select query
        query = f"SELECT * FROM {table_name};"
        cursor.execute(query)
        
        # 3. Fetch all row data
        data = cursor.fetchall()
        
        # 4. Extract column names from the cursor metadata
        column_names = [desc[0] for desc in cursor.description]
        
        cursor.close()
        return data, column_names

    except mysql.connector.Error as err:
        print(f"Error while reading from table '{table_name}': {err}")
        # Return empty lists so app.py doesn't unpack a NoneType and crash
        return [], []
        
    finally:
        # 5. Ensure connection clean up happens
        if connection and connection.is_connected():
            connection.close()