# 🎯 Smart Flashcards Setup Instructions

## Prerequisites
- Python 3.8+
- Node.js 16+
- MySQL 8.0+

## 🗄️ Database Setup

1. **Install MySQL** (if not already installed)
   - Download from: https://dev.mysql.com/downloads/mysql/
   - Install and set up root password

2. **Create Database**
   ```sql
   -- Open MySQL command line or MySQL Workbench
   -- Run the setup_mysql.sql file
   source d:/kidz/setup_mysql.sql;
   ```

3. **Update Database Configuration**
   - Edit `backend/database.py`
   - Update MySQL connection details:
   ```python
   self.connection = mysql.connector.connect(
       host='localhost',
       database='smart_flashcards',
       user='root',
       password='YOUR_MYSQL_PASSWORD',  # Change this
       port=3306
   )
   ```

## 🔧 Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the Flask server**
   ```bash
   python app.py
   ```
   Server will run on: http://localhost:5000

## 🎨 Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install Node.js dependencies**
   ```bash
   npm install
   ```

3. **Start the React development server**
   ```bash
   npm start
   ```
   App will open on: http://localhost:3000

## 👨💼 Admin Access

**Default Admin Credentials:**
- Username: `admin`
- Password: `admin123`

**Admin Features:**
- View all registered users
- Monitor learning progress
- Analytics dashboard
- User management

## 👥 User Features

**Registration:**
- Create parent account
- Add child information
- Select grade level (LKG/UKG/Prep)

**Learning Features:**
- Interactive flashcards
- AI-powered quizzes
- Simple games
- Progress tracking
- Educational videos

## 🎯 Testing the Application

1. **Create a test user account**
   - Click "Create Account"
   - Fill in parent and child details
   - Login with new credentials

2. **Test learning features**
   - Navigate to LKG/UKG/Prep
   - Try flashcards, quizzes, and games
   - Check progress in dashboard

3. **Test admin features**
   - Login as admin
   - View user management
   - Check analytics

## 🔧 Troubleshooting

**Database Connection Issues:**
- Verify MySQL is running
- Check database credentials in `database.py`
- Ensure `smart_flashcards` database exists

**Backend Issues:**
- Check if all Python packages are installed
- Verify Flask server is running on port 5000
- Check console for error messages

**Frontend Issues:**
- Ensure all npm packages are installed
- Check if React dev server is running on port 3000
- Verify proxy configuration in package.json

**Authentication Issues:**
- Clear browser localStorage
- Check JWT token configuration
- Verify backend authentication endpoints

## 📊 Database Schema

**Users Table:**
- id, username, email, password_hash
- full_name, child_name, child_age, grade_level
- is_admin, created_at, last_login

**Progress Table:**
- id, user_id, grade, topic, activity
- accuracy, time_spent, created_at

## 🚀 Production Deployment

1. **Update Security Settings**
   - Change JWT secret key
   - Update Flask secret key
   - Use environment variables for sensitive data

2. **Database Configuration**
   - Use production MySQL server
   - Set up proper user permissions
   - Enable SSL connections

3. **Frontend Build**
   ```bash
   npm run build
   ```

4. **Server Configuration**
   - Use production WSGI server (Gunicorn)
   - Set up reverse proxy (Nginx)
   - Configure HTTPS

## 🎉 Success!

Your Smart Flashcards application is now ready! 

- **Users** can register, login, and track their children's learning progress
- **Admins** can manage users and view comprehensive analytics
- **Children** can enjoy interactive learning with AI-powered recommendations

Happy Learning! 🌟📚🎯