import sys
from config import DB_DETAIL

def main():
    env = sys.argv[1]
    db_details = DB_DETAIL[env]
    print(db_details)

if __name__ == "__main__":
    main()