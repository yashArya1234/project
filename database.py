import mysql.connector

def get_connection():

    con = mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="Yashovardhan@2004",
        database="movie_booking"
    )

    return con