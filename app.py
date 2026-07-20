import sys
from util import get_tables, load_db_details, get_mysql_connection, get_postgres_connection
from read import read_table
from write import build_insert_query, insert_data

def main():
    if len(sys.argv) < 2:
        print("Usage: python app.py <env>")
        sys.exit(1)
        
    env = sys.argv[1]
    db_details = load_db_details(env)
    tables = get_tables('table_list')
    
    # Mapping table names to their true PostgreSQL primary key column names
    pk_mapping = {
        'customers': 'customer_id',
        'departments': 'department_id'
    }
    
    # 1. Connect to Source (MySQL)
    src_conn = get_mysql_connection(db_details['source'])
    # 2. Connect to Target (PostgreSQL)
    tgt_conn = get_postgres_connection(db_details['target'])
    
    if not src_conn or not tgt_conn:
        print("Pipeline initialization aborted due to connection failures.")
        return

    src_cursor = src_conn.cursor()
    tgt_cursor = tgt_conn.cursor()

    try:
        for table_name in tables['table_name']:
            print(f'Extracting from MySQL: {table_name}')
            data, column_names = read_table(db_details['source'], table_name)
            
            if not data:
                print(f"No data found or read failed for {table_name}. Skipping loading phase.")
                continue
                
            print(f'Loading into PostgreSQL: {table_name}')
            
            # Look up the actual primary key, defaulting to 'id' if missing
            primary_key = pk_mapping.get(table_name, 'id')
            
            # Pass the structural key to build the correct ON CONFLICT clause
            query = build_insert_query(table_name, column_names, primary_key=primary_key)
            
            inserted_count = insert_data(tgt_conn, tgt_cursor, query, data, batch_size=100)
            print(f'Successfully transferred {inserted_count} rows for {table_name}.\n')

    finally:
        src_cursor.close()
        src_conn.close()
        tgt_cursor.close()
        tgt_conn.close()
        print("All database pipeline vectors closed cleanly.")

if __name__ == '__main__':
    main()