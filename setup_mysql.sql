-- Smart Flashcards MySQL Database Setup
-- Run this script in your MySQL database

CREATE DATABASE IF NOT EXISTS smart_flashcards;
USE smart_flashcards;

-- Users table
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
);

-- Progress table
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
);

-- Insert default admin user (password: admin123)
INSERT IGNORE INTO users (username, email, password_hash, full_name, is_admin) 
VALUES ('admin', 'admin@smartflashcards.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj/VcSAg/9u2', 'Administrator', TRUE);

-- Sample data for testing
INSERT IGNORE INTO users (username, email, password_hash, full_name, child_name, child_age, grade_level) 
VALUES 
('parent1', 'parent1@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj/VcSAg/9u2', 'John Doe', 'Emma Doe', 5, 'lkg'),
('parent2', 'parent2@example.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewdBPj/VcSAg/9u2', 'Jane Smith', 'Alex Smith', 6, 'ukg');

-- Sample progress data
INSERT INTO progress (user_id, grade, topic, activity, accuracy, time_spent) VALUES
(2, 'lkg', 'alphabet', 'flashcards', 0.85, 120),
(2, 'lkg', 'numbers', 'quiz', 0.90, 90),
(2, 'lkg', 'colors', 'game', 0.75, 150),
(3, 'ukg', 'math', 'quiz', 0.80, 180),
(3, 'ukg', 'word_formation', 'flashcards', 0.95, 100);

SELECT 'Database setup completed successfully!' as status;