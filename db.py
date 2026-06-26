import psycopg2


def connect_db():
    """
    Establish connection to PostgreSQL database
    """

    try:
        conn = psycopg2.connect(
            host="localhost",
            database="screen_record",
            user="postgres",
            password="qwer1234"
        )

        return conn

    except Exception as e:
        print("Database connection error:", e)
        return None



def insert_recording(data):
    """
    Inserts recording metadata into database

    Args:
        data (dict): metadata dictionary
    """

    conn = None
    cur = None

    try:

        conn = connect_db()

        if conn is None:
            return


        cur = conn.cursor()


        query = """
        INSERT INTO recordings 
        (file_name, file_path, duration, fps, resolution, file_size, status)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """


        values = (
            data["file_name"],
            data["file_path"],
            data["duration"],
            data["fps"],
            data["resolution"],
            data["file_size"],
            data["status"]
        )


        cur.execute(query, values)

        conn.commit()

        print("Recording metadata saved successfully")


    except Exception as e:

        print("Database insert error:", e)


    finally:

        if cur:
            cur.close()

        if conn:
            conn.close()