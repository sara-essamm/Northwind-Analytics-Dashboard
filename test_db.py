from database import DB_PASSWORD, test_connection

print("Password loaded:", DB_PASSWORD is not None)
print("Password is empty:", DB_PASSWORD == "")

test_connection()