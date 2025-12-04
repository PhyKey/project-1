import os
from src.load.load_data import connect_db

CONN_TEST = "postgresql://neondb_owner:npg_UqCDb7LO8GJm@ep-fancy-mouse-a1ugksv6-pooler.ap-southeast-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"

def test_db_connection():
    conn_str = os.getenv("DB_CONN_STR", CONN_TEST)
    assert conn_str is not None
    conn = connect_db(conn_str)
    assert conn is not None
    conn.close()
