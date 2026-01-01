from database import db
import bcrypt

# Delete existing admin user
cursor = db.connection.cursor()
cursor.execute("DELETE FROM users WHERE username = 'admin'")
db.connection.commit()

# Create new admin user with correct password
password_hash = bcrypt.hashpw('admin123'.encode('utf-8'), bcrypt.gensalt())

insert_query = """
INSERT INTO users (username, email, password_hash, full_name, is_admin)
VALUES (%s, %s, %s, %s, %s)
"""

cursor.execute(insert_query, ('admin', 'admin@smartflashcards.com', password_hash, 'Administrator', True))
db.connection.commit()
cursor.close()

print("Admin user recreated successfully!")

# Test authentication
result = db.authenticate_user('admin', 'admin123')
print('Auth test result:', result is not None)
if result:
    print('Admin user authenticated successfully!')
else:
    print('Authentication still failing')