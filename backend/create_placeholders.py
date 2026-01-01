#!/usr/bin/env python3
"""
Script to create placeholder image and sound directories for the Smart Flashcards app.
This creates the directory structure needed for the flashcard media files.
"""

import os

def create_directory_structure():
    """Create the required directory structure for media files."""
    
    base_dir = os.path.dirname(os.path.abspath(__file__))
    static_dir = os.path.join(base_dir, 'static')
    
    # Create main directories
    directories = [
        os.path.join(static_dir, 'images'),
        os.path.join(static_dir, 'sounds'),
    ]
    
    # Create image subdirectories for different content
    image_files = [
        'apple.jpg', 'ball.jpg', 'cat.jpg', 'dog.jpg', 'elephant.jpg',
        'one.jpg', 'two.jpg', 'three.jpg', 'four.jpg', 'five.jpg',
        'red.jpg', 'blue.jpg', 'green.jpg', 'yellow.jpg',
        'lion.jpg', 'cow.jpg', 'banana.jpg', 'orange.jpg',
        'sun.jpg', 'rain.jpg', 'butterfly.jpg', 'rainbow.jpg',
        'placeholder.jpg'
    ]
    
    # Create sound files list
    sound_files = [
        'apple.mp3', 'ball.mp3', 'cat.mp3', 'dog.mp3', 'elephant.mp3',
        'one.mp3', 'two.mp3', 'three.mp3', 'four.mp3', 'five.mp3',
        'red.mp3', 'blue.mp3', 'green.mp3', 'yellow.mp3',
        'lion.mp3', 'cow.mp3', 'banana.mp3', 'orange.mp3'
    ]
    
    # Create directories
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"Created directory: {directory}")
    
    # Create placeholder files (empty files for now)
    images_dir = os.path.join(static_dir, 'images')
    sounds_dir = os.path.join(static_dir, 'sounds')
    
    for image_file in image_files:
        file_path = os.path.join(images_dir, image_file)
        if not os.path.exists(file_path):
            with open(file_path, 'w') as f:
                f.write(f"# Placeholder for {image_file}")
            print(f"Created placeholder: {file_path}")
    
    for sound_file in sound_files:
        file_path = os.path.join(sounds_dir, sound_file)
        if not os.path.exists(file_path):
            with open(file_path, 'w') as f:
                f.write(f"# Placeholder for {sound_file}")
            print(f"Created placeholder: {file_path}")
    
    print("\n✅ Directory structure created successfully!")
    print("\n📝 Next steps:")
    print("1. Replace placeholder image files with actual images")
    print("2. Replace placeholder sound files with actual audio files")
    print("3. Ensure images are in JPG format and sounds are in MP3 format")
    print("4. Images should be approximately 300x200 pixels for best display")

if __name__ == "__main__":
    create_directory_structure()