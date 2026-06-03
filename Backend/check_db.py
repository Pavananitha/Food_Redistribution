from db import get_db_connection, release_db_connection
import json

def dump_db():
    conn = get_db_connection()
    if not conn:
        print("Could not connect to DB")
        return
    
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id, organization_name, email, role FROM users;")
            users = cur.fetchall()
            print("USERS:")
            for u in users: print(u)
            
            cur.execute("SELECT id, restaurant_id, food_type, status FROM donations;")
            donations = cur.fetchall()
            print("\nDONATIONS:")
            for d in donations: print(d)
            
            cur.execute("SELECT id, donation_id, ngo_id, status FROM pickup_requests;")
            requests = cur.fetchall()
            print("\nREQUESTS:")
            for r in requests: print(r)
            
            cur.execute("SELECT id, donation_id, sender_id, receiver_id, message_content FROM messages;")
            msgs = cur.fetchall()
            print("\nMESSAGES:")
            for m in msgs: print(m)
            
    except Exception as e:
        print(f"Error: {e}")
    finally:
        release_db_connection(conn)

if __name__ == "__main__":
    dump_db()
