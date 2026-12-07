from app.database import check_connection

database = check_connection()

print("Connected successfully!")
print("Database:", database)