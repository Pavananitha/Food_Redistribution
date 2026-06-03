from db import get_db_connection

def reset_all_passwords_plaintext():
    # Set all passwords to plain text 'pavan123' as requested
    password = 'pavan123'
    
    conn = get_db_connection()
    if not conn:
        print("Failed to connect to DB")
        return
        
    try:
        with conn.cursor() as cur:
            cur.execute("UPDATE users SET password_hash = %s", (password,))
            updated_count = cur.rowcount
            print(f"Updated {updated_count} users to plain-text password: '{password}'")
            conn.commit()
    except Exception as e:
        print(f"Error: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    reset_all_passwords_plaintext()
