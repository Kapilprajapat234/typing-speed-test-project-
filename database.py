import mysql.connector

conn = mysql.connector.connect(
    host = "localhost" , 
    user = "root", 
    password = "kapil", 
    database = "typing_speed_test" , 
)

if conn.is_connected() :
    print("database connected successfully")