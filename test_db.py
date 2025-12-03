from db import get_connection

def main():
    try:
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM jl_books")
        count, = cur.fetchone()
        print("Connection OK. jl_books rows:", count)
    except Exception as e:
        print("ERROR:", e)
    finally:
        try:
            cur.close()
            conn.close()
        except:
            pass

if __name__ == "__main__":
    main()
