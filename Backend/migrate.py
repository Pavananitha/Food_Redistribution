from db import get_db_connection, release_db_connection

def run_migration():
    conn = get_db_connection()
    if not conn:
        print("Could not connect to DB")
        return
    
    try:
        with conn.cursor() as cur:
            # 1. Add the column if it doesn't exist
            print("Adding accepted_ngo_id column to donations...")
            cur.execute("""
                ALTER TABLE donations 
                ADD COLUMN IF NOT EXISTS accepted_ngo_id INTEGER REFERENCES users(id);
            """)
            
            # 2. Backfill existing accepted requests
            print("Backfilling accepted_ngo_id from existing requests...")
            cur.execute("""
                UPDATE donations d
                SET accepted_ngo_id = pr.ngo_id
                FROM pickup_requests pr
                WHERE d.id = pr.donation_id AND pr.status = 'accepted';
            """)
            
            conn.commit()
            print("Migration successful!")
    except Exception as e:
        print(f"Migration failed: {e}")
        if conn: conn.rollback()
    finally:
        release_db_connection(conn)

if __name__ == "__main__":
    run_migration()
