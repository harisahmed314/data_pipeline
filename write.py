from typing import List, Tuple

# Inside write.py

def build_insert_query(table_name: str, column_names: list, primary_key: str) -> str:
    """
    Generates a PostgreSQL compatible upsert/ignore query using the explicit primary key.
    """
    cols = ", ".join(column_names)
    placeholders = ", ".join(["%s"] * len(column_names))
    
    # Using the dynamically passed primary_key variable instead of a hardcoded 'id'
    query = f"""
        INSERT INTO {table_name} ({cols}) 
        VALUES ({placeholders})
        ON CONFLICT ({primary_key}) DO NOTHING;
    """
    return query

def insert_data(connection, cursor, query: str, data: list, batch_size: int = 100) -> int:
    total_inserted = 0
    try:
        for i in range(0, len(data), batch_size):
            batch = data[i:i + batch_size]
            cursor.executemany(query, batch)
            total_inserted += len(batch)
            print(f"Batch inserted to Postgres: {len(batch)} records.")
        connection.commit()
        return total_inserted
    except Exception as e:
        print(f"PostgreSQL batch insert failed: {e}")
        connection.rollback()
        return 0

# Inside write.py

def build_insert_query(table_name: str, column_names: list) -> str:
    """
    Dynamically generates a parameterized INSERT IGNORE query 
    to automatically handle duplicate primary key entries.
    """
    cols = ", ".join(column_names)
    placeholders = ", ".join(["%s"] * len(column_names))
    
    # 👈 CRITICAL CHANGE: Added 'IGNORE' here
    query = f"INSERT IGNORE INTO {table_name} ({cols}) VALUES ({placeholders})"
    return query    


def build_insert_query(table_name: str, column_names: list, primary_key: str = 'id') -> str:
    """
    Generates a PostgreSQL compatible upsert/ignore query.
    """
    cols = ", ".join(column_names)
    placeholders = ", ".join(["%s"] * len(column_names))
    
    # PostgreSQL syntax to skip duplicates on conflicts
    query = f"""
        INSERT INTO {table_name} ({cols}) 
        VALUES ({placeholders})
        ON CONFLICT ({primary_key}) DO NOTHING;
    """
    return query

def insert_data(connection, cursor, query: str, data: list, batch_size: int = 100) -> int:
    total_inserted = 0
    try:
        for i in range(0, len(data), batch_size):
            batch = data[i:i + batch_size]
            cursor.executemany(query, batch)
            total_inserted += len(batch)
            print(f"Batch inserted to Postgres: {len(batch)} records.")
        connection.commit()
        return total_inserted
    except Exception as e:
        print(f"PostgreSQL batch insert failed: {e}")
        connection.rollback()
        return 0