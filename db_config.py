import mysql.connector

# Function for Database connection
def get_database_connection():

    connection = mysql.connector.connect(
        host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user="4ZLfpKoWTb75611.root",
        password="RFrRkK5Qg9SdvzuI",
        database="student_task_manager",
        port=4000
    )

    return connection