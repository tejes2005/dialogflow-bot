import mysql.connector
from mysql.connector import Error

def get_order_status(order_id: int):
    try:
        # Create a connection to the database
        cnx = mysql.connector.connect(
            host="localhost",       # e.g. 'localhost' or an IP address
            user="root",
            password="root",
            database="pandeyji_eatery"
        )

        # Create a cursor object
        cursor = cnx.cursor()

        # Write the SQL query
        query = "SELECT status FROM order_tracking WHERE order_id = %s"

        # Execute the query
        cursor.execute(query, (order_id,))

        # Fetch the result
        result = cursor.fetchone()

        # Close the cursor and connection
        cursor.close()
        cnx.close()

        # Return the status if found
        if result is not None:
            return result[0]   # first column = status
        else:
            return None

    except Error as e:
        print(f"❌ Database error: {e}")
        return None

