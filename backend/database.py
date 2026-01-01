import mysql.connector
from mysql.connector import Error
import bcrypt
from datetime import datetime
import os

class Database:
    def __init__(self):
        self.connection = None
        self.connect()
        self.create_tables()
    
    def connect(self):
        try:
            self.connection = mysql.connector.connect(
                host='localhost',
                database='smart_flashcards',
                user='root',
                password='root',  # Change this to your actual MySQL password
                port=3306
            )
            if self.connection.is_connected():
                print("Connected to MySQL database")
        except Error as e:
            print(f"Error connecting to MySQL: {e}")
    
    def create_tables(self):
        if not self.connection:
            return
        
        cursor = self.connection.cursor()
        
        # Users table
        users_table = """
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(50) UNIQUE NOT NULL,
            email VARCHAR(100) UNIQUE NOT NULL,
            password_hash VARCHAR(255) NOT NULL,
            full_name VARCHAR(100) NOT NULL,
            child_name VARCHAR(100),
            child_age INT,
            grade_level VARCHAR(10),
            is_admin BOOLEAN DEFAULT FALSE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            last_login TIMESTAMP NULL
        )
        """
        
        # Progress table
        progress_table = """
        CREATE TABLE IF NOT EXISTS progress (
            id INT AUTO_INCREMENT PRIMARY KEY,
            user_id INT,
            grade VARCHAR(10) NOT NULL,
            topic VARCHAR(50) NOT NULL,
            activity VARCHAR(50) NOT NULL,
            accuracy DECIMAL(5,4) NOT NULL,
            time_spent INT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        )
        """
        
        try:
            cursor.execute(users_table)
            cursor.execute(progress_table)
            self.connection.commit()
            
            # Create default admin user
            self.create_admin_user()
            
        except Error as e:
            print(f"Error creating tables: {e}")
        finally:
            cursor.close()
    
    def create_admin_user(self):
        cursor = self.connection.cursor()
        
        # Check if admin exists
        cursor.execute("SELECT id FROM users WHERE username = 'admin'")
        if cursor.fetchone():
            cursor.close()
            return
        
        # Create admin user
        password_hash = bcrypt.hashpw('admin123'.encode('utf-8'), bcrypt.gensalt())
        
        insert_query = """
        INSERT INTO users (username, email, password_hash, full_name, is_admin)
        VALUES (%s, %s, %s, %s, %s)
        """
        
        try:
            cursor.execute(insert_query, ('admin', 'admin@smartflashcards.com', password_hash, 'Administrator', True))
            self.connection.commit()
            print("Admin user created: username=admin, password=admin123")
        except Error as e:
            print(f"Error creating admin user: {e}")
        finally:
            cursor.close()
    
    def create_user(self, username, email, password, full_name, child_name=None, child_age=None, grade_level=None):
        cursor = self.connection.cursor()
        
        password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
        
        insert_query = """
        INSERT INTO users (username, email, password_hash, full_name, child_name, child_age, grade_level)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        
        try:
            cursor.execute(insert_query, (username, email, password_hash, full_name, child_name, child_age, grade_level))
            self.connection.commit()
            return cursor.lastrowid
        except Error as e:
            print(f"Error creating user: {e}")
            return None
        finally:
            cursor.close()
    
    def authenticate_user(self, username, password):
        cursor = self.connection.cursor(dictionary=True)
        
        query = "SELECT * FROM users WHERE username = %s"
        
        try:
            cursor.execute(query, (username,))
            user = cursor.fetchone()
            
            if user and bcrypt.checkpw(password.encode('utf-8'), user['password_hash'].encode('utf-8')):
                # Update last login
                update_query = "UPDATE users SET last_login = %s WHERE id = %s"
                cursor.execute(update_query, (datetime.now(), user['id']))
                self.connection.commit()
                
                # Remove password hash from returned data
                del user['password_hash']
                return user
            return None
        except Error as e:
            print(f"Error authenticating user: {e}")
            return None
        finally:
            cursor.close()
    
    def get_all_users(self):
        cursor = self.connection.cursor(dictionary=True)
        
        query = """
        SELECT id, username, email, full_name, child_name, child_age, 
               grade_level, is_admin, created_at, last_login
        FROM users ORDER BY created_at DESC
        """
        
        try:
            cursor.execute(query)
            return cursor.fetchall()
        except Error as e:
            print(f"Error fetching users: {e}")
            return []
        finally:
            cursor.close()
    
    def save_progress(self, user_id, grade, topic, activity, accuracy, time_spent):
        cursor = self.connection.cursor()
        
        insert_query = """
        INSERT INTO progress (user_id, grade, topic, activity, accuracy, time_spent)
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        
        try:
            cursor.execute(insert_query, (user_id, grade, topic, activity, accuracy, time_spent))
            self.connection.commit()
            return cursor.lastrowid
        except Error as e:
            print(f"Error saving progress: {e}")
            return None
        finally:
            cursor.close()
    
    def get_user_progress(self, user_id):
        cursor = self.connection.cursor(dictionary=True)
        
        query = """
        SELECT * FROM progress 
        WHERE user_id = %s 
        ORDER BY created_at DESC
        """
        
        try:
            cursor.execute(query, (user_id,))
            return cursor.fetchall()
        except Error as e:
            print(f"Error fetching progress: {e}")
            return []
        finally:
            cursor.close()
    
    def get_all_progress(self):
        cursor = self.connection.cursor(dictionary=True)
        
        query = """
        SELECT p.*, u.username, u.full_name, u.child_name
        FROM progress p
        JOIN users u ON p.user_id = u.id
        ORDER BY p.created_at DESC
        """
        
        try:
            cursor.execute(query)
            return cursor.fetchall()
        except Error as e:
            print(f"Error fetching all progress: {e}")
            return []
        finally:
            cursor.close()
    
    def close(self):
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("MySQL connection closed")

# Global database instance
db = Database()