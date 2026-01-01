import random
import re
from datetime import datetime

class KidzChatbot:
    def __init__(self):
        self.responses = {
            'greeting': [
                "Hi there! I'm your learning buddy! 🌟 What would you like to learn today?",
                "Hello! Ready for some fun learning? 🎉 How can I help you?",
                "Hey kiddo! 👋 I'm here to help you learn new things!",
                "Hi! Let's make learning fun together! 🚀 What interests you?"
            ],
            'games': [
                "🎮 Let's play! I know amazing games: Memory Match, Word Builder, Number Hunt, Color Quest! Which sounds fun?",
                "🎲 Game time! How about 'Guess the Animal Sound' or 'Complete the Pattern'? Ready to play?",
                "🎪 Fun games ahead! Try 'Rhyming Words', 'Shape Detective', or 'Math Race'! Pick your favorite!",
                "🎯 Interactive fun! Let's play 'Story Builder' - you say a word, I continue the story! Start with any word!"
            ],
            'videos': [
                "📺 I love educational videos! Want to watch 'Dancing Numbers', 'Singing Alphabet', or 'Animal Adventures'?",
                "🎬 Video time! How about 'Magic Shapes', 'Color Symphony', or 'Counting with Friends'?",
                "📹 Fun videos await! Try 'Phonics Party', 'Math Monsters', or 'Science Explorers'! Which one?",
                "🎥 Let's watch and learn! 'Story Time Theater', 'Puzzle Palace', or 'Wonder World' - you choose!"
            ],
            'alphabet': [
                "The alphabet has 26 letters! A, B, C... Can you say them with me? 🔤",
                "Letters are like building blocks for words! Which letter would you like to learn about? 📝",
                "Every letter has a sound! A says 'ah', B says 'buh'... Want to practice? 🎵"
            ],
            'numbers': [
                "Numbers help us count! 1, 2, 3... How high can you count? 🔢",
                "Math is like a fun puzzle! Let's solve some together! 🧮",
                "Numbers are everywhere! Can you count the fingers on your hand? ✋"
            ],
            'colors': [
                "Colors make the world beautiful! Red like apples, blue like the sky! 🌈",
                "I love colors! What's your favorite color? Mine changes every day! 🎨",
                "Colors help us describe things! The sun is yellow, grass is green! ☀️🌱"
            ],
            'animals': [
                "Animals are amazing! Lions roar, cats meow, dogs bark! What sound do you make? 🦁🐱🐶",
                "Every animal is special! Some fly, some swim, some run fast! 🦅🐠🐎",
                "Animals live in different places - forests, oceans, farms! Where would you like to visit? 🌳🌊🚜"
            ],
            'encouragement': [
                "You're doing great! Keep learning! 🌟",
                "Wow! You're so smart! 🧠✨",
                "I'm proud of you! Learning is fun! 🎉",
                "You're amazing! Keep asking questions! 💫",
                "Great job! You're getting better every day! 🏆"
            ],
            'help': [
                "I can help you with letters, numbers, colors, animals, and more! What would you like to explore? 🎯",
                "Ask me about anything you want to learn! I love helping curious minds! 🤔💡",
                "I'm here to make learning fun! Try asking about your favorite topic! 📚"
            ],
            'games': [
                "🎮 Let's play! I know amazing games: Memory Match, Word Builder, Number Hunt, Color Quest! Which sounds fun?",
                "🎲 Game time! How about 'Guess the Animal Sound' or 'Complete the Pattern'? Ready to play?",
                "🎪 Fun games ahead! Try 'Rhyming Words', 'Shape Detective', or 'Math Race'! Pick your favorite!",
                "🎯 Interactive fun! Let's play 'Story Builder' - you say a word, I continue the story! Start with any word!"
            ],
            'default': [
                "That's interesting! Tell me more! 🤔",
                "I love learning new things with you! What else would you like to know? 💭",
                "You're so curious! That's wonderful! Keep asking questions! ❓",
                "Hmm, that's a great question! Let's explore it together! 🔍",
                "Want to try something fun? Ask me for a joke, riddle, game, or story! 🎉",
                "I'm full of surprises! Try saying 'tell me a fact' or 'let's play a game'! ✨"
            ]
        }
        
        self.patterns = {
            'greeting': [r'\b(hi|hello|hey|good morning|good afternoon)\b'],
            'alphabet': [r'\b(letter|alphabet|abc|spell)\b'],
            'numbers': [r'\b(number|count|math|add|subtract)\b'],
            'colors': [r'\b(color|red|blue|green|yellow|orange|purple|pink)\b'],
            'animals': [r'\b(animal|cat|dog|lion|elephant|bird|fish)\b'],
            'help': [r'\b(help|what can you do|assist)\b'],
            'games': [r'\b(game|play|fun|quiz|match|interactive|activity)\b'],
            'videos': [r'\b(video|watch|show|movie|cartoon|animation)\b'],
            'encouragement': [r'\b(good job|well done|thank you|thanks)\b']
        }
        
        self.learning_facts = {
            'alphabet': [
                "Did you know? The letter 'A' is the first letter in many languages! 🅰️",
                "Fun fact: The word 'alphabet' comes from the first two Greek letters: alpha and beta! 🇬🇷",
                "Amazing! There are 26 letters in English, but some languages have more or fewer! 🌍"
            ],
            'numbers': [
                "Cool fact: Zero was invented in India! Before that, people didn't have a symbol for 'nothing'! 🇮🇳",
                "Did you know? Your fingers are your first calculator! That's why we count to 10! ✋✋",
                "Fun fact: The number 7 is considered lucky in many cultures! 🍀"
            ],
            'colors': [
                "Amazing! Rainbows have 7 colors: Red, Orange, Yellow, Green, Blue, Indigo, Violet! 🌈",
                "Did you know? Pink isn't in the rainbow, but our eyes create it by mixing red and white! 💗",
                "Cool fact: Bees can see ultraviolet colors that humans can't see! 🐝"
            ],
            'animals': [
                "Wow! A group of lions is called a 'pride'! 🦁👑",
                "Amazing! Elephants can remember things for many, many years! 🐘🧠",
                "Did you know? Dolphins have names for each other, just like people do! 🐬"
            ]
        }

    def get_response(self, message, grade_level='lkg'):
        message = message.lower().strip()
        
        # Math solver
        if self.is_math_question(message):
            return self.solve_math(message)
        
        # Spelling helper
        if 'spell' in message or 'spelling' in message:
            return self.help_spelling(message)
        
        # Story generator
        if 'story' in message or 'tell me about' in message:
            return self.generate_story(message, grade_level)
        
        # Quiz generator
        if 'quiz' in message or 'test me' in message:
            return self.generate_mini_quiz(grade_level)
        
        # Interactive games
        if any(word in message for word in ['game', 'play', 'interactive', 'activity']):
            return self.suggest_interactive_game(grade_level)
        
        # Video suggestions
        if any(word in message for word in ['video', 'watch', 'show', 'cartoon']):
            return self.suggest_educational_video(grade_level)
        
        # Check for specific patterns
        for category, patterns in self.patterns.items():
            for pattern in patterns:
                if re.search(pattern, message, re.IGNORECASE):
                    response = random.choice(self.responses[category])
                    
                    # Add a learning fact sometimes
                    if category in self.learning_facts and random.random() < 0.3:
                        fact = random.choice(self.learning_facts[category])
                        response += f"\n\n{fact}"
                    
                    return response
        
        # Grade-specific responses
        if grade_level == 'lkg':
            return self.get_lkg_response(message)
        elif grade_level == 'ukg':
            return self.get_ukg_response(message)
        elif grade_level == 'prep':
            return self.get_prep_response(message)
        
        # Fun activities based on keywords
        if 'joke' in message or 'funny' in message:
            return self.tell_educational_joke(grade_level)
        
        if 'riddle' in message or 'puzzle' in message:
            return self.give_riddle(grade_level)
        
        if 'fact' in message or 'did you know' in message:
            return self.share_fun_fact(grade_level)
        
        return random.choice(self.responses['default'])
    
    def tell_educational_joke(self, grade_level):
        jokes = {
            'lkg': [
                "🤣 Why did the banana go to the doctor? Because it wasn't peeling well! Get it? Peeling! 🍌",
                "😄 What do you call a sleeping bull? A bulldozer! Zzz... 🐂💤",
                "😂 Why don't elephants use computers? They're afraid of the mouse! 🐘🖱️"
            ],
            'ukg': [
                "🤣 What's a math teacher's favorite place in NYC? Times Square! Get it? Times! ✖️",
                "😄 Why was 6 afraid of 7? Because 7, 8 (ate), 9! 😱",
                "😂 What do you call a bear with no teeth? A gummy bear! 🐻🍬"
            ],
            'prep': [
                "🤣 Why don't scientists trust atoms? Because they make up everything! ⚛️",
                "😄 What do you call a dinosaur that crashes his car? Tyrannosaurus Wrecks! 🦕💥",
                "😂 Why did the math book look so sad? Because it had too many problems! 📚😢"
            ]
        }
        return random.choice(jokes.get(grade_level, jokes['lkg']))
    
    def give_riddle(self, grade_level):
        riddles = {
            'lkg': [
                "🤔 I'm yellow and bright, I shine in the sky. I help flowers grow and keep you dry. What am I? (The Sun!) ☀️",
                "🧩 I have four legs but cannot walk. I help you eat but cannot talk. What am I? (A table!) 🪑",
                "🎯 I'm red and round, I grow on trees. I'm crunchy and sweet, healthy as can be! What am I? (An apple!) 🍎"
            ],
            'ukg': [
                "🤔 I have hands but cannot clap. I have a face but cannot nap. I tell you time throughout the day. What am I? (A clock!) 🕐",
                "🧩 I'm full of letters but not a word. I carry messages like a bird. What am I? (A mailbox!) 📮",
                "🎯 The more you take away from me, the bigger I become. What am I? (A hole!) 🕳️"
            ],
            'prep': [
                "🤔 I have cities but no houses, forests but no trees, water but no fish. What am I? (A map!) 🗺️",
                "🧩 I'm not alive but I grow, I don't have lungs but I need air. What am I? (Fire!) 🔥",
                "🎯 What gets wetter the more it dries? (A towel!) 🏖️"
            ]
        }
        return random.choice(riddles.get(grade_level, riddles['lkg']))
    
    def share_fun_fact(self, grade_level):
        facts = {
            'lkg': [
                "🌟 Fun Fact: A group of flamingos is called a 'flamboyance'! How fancy! 🦩✨",
                "🎈 Did you know? Honey never spoils! Ancient honey found in pyramids is still good to eat! 🍯",
                "🌈 Amazing! Butterflies taste with their feet! They land on flowers to taste if they're sweet! 🦋"
            ],
            'ukg': [
                "🌟 Fun Fact: Octopuses have three hearts and blue blood! How cool is that? 🐙💙",
                "🎈 Did you know? A group of owls is called a 'parliament'! They must be very wise! 🦉🏛️",
                "🌈 Amazing! Penguins can jump 6 feet high! That's like jumping over a tall person! 🐧⬆️"
            ],
            'prep': [
                "🌟 Fun Fact: Your brain uses 20% of your body's energy! That's why learning makes you hungry! 🧠⚡",
                "🎈 Did you know? Lightning is 5 times hotter than the surface of the sun! ⚡☀️",
                "🌈 Amazing! There are more possible chess games than atoms in the observable universe! ♟️🌌"
            ]
        }
        return random.choice(facts.get(grade_level, facts['lkg']))
    
    def get_lkg_response(self, message):
        lkg_responses = [
            "For LKG, let's start with simple things! Try learning letters A-Z or counting 1-10! 🎯",
            "LKG is perfect for exploring colors, shapes, and animal sounds! What interests you? 🌈",
            "Let's make learning fun! Would you like to see pictures of animals or practice letters? 📸"
        ]
        return random.choice(lkg_responses)
    
    def get_ukg_response(self, message):
        ukg_responses = [
            "UKG is great for making words! Can you spell CAT or DOG? Let's try together! 🐱🐶",
            "In UKG, we can do simple math like 2+1=3! Want to practice? ➕",
            "UKG students love word games! Let's play with letters and make new words! 🎮"
        ]
        return random.choice(ukg_responses)
    
    def get_prep_response(self, message):
        prep_responses = [
            "Prep level is exciting! We can solve bigger math problems and read stories! 📚",
            "For Prep, let's try spelling longer words or learning about science! 🔬",
            "Prep students are ready for challenges! Want to try a puzzle or learn new vocabulary? 🧩"
        ]
        return random.choice(prep_responses)
    
    def get_learning_suggestion(self, grade_level, topic=None):
        suggestions = {
            'lkg': [
                "Try the alphabet flashcards! Each letter has a fun picture! 🔤",
                "Count with me! Let's see how high you can go! 🔢",
                "Colors are everywhere! Can you find something red around you? 🔴",
                "Animal sounds are fun! What does a cow say? 🐄"
            ],
            'ukg': [
                "Let's make words! Start with simple ones like CAT, DOG, SUN! ☀️",
                "Math time! Try adding small numbers like 2+3! ➕",
                "Memory games are great! Can you remember where the matching cards are? 🃏",
                "Body parts are important! Point to your eyes, nose, and ears! 👁️👃👂"
            ],
            'prep': [
                "Challenge yourself with bigger math problems! 📊",
                "Read a short story and tell me what you learned! 📖",
                "Spell longer words like ELEPHANT or BUTTERFLY! 🐘🦋",
                "Learn about science! Why does it rain? What makes plants grow? 🌧️🌱"
            ]
        }
        
        return random.choice(suggestions.get(grade_level, suggestions['lkg']))
    
    def get_motivational_message(self):
        messages = [
            "You're doing amazing! Every question you ask makes you smarter! 🧠✨",
            "Keep being curious! The world is full of wonderful things to learn! 🌍",
            "I believe in you! You can learn anything you set your mind to! 💪",
            "Learning is like collecting treasures for your mind! Keep collecting! 💎",
            "You're growing smarter every day! I'm so proud of you! 🌟"
        ]
        return random.choice(messages)
    
    def is_math_question(self, message):
        return any(op in message for op in ['+', '-', '×', '*', '÷', '/', 'plus', 'minus', 'times', 'divided'])
    
    def solve_math(self, message):
        try:
            # Simple math solver
            if '+' in message or 'plus' in message:
                nums = re.findall(r'\d+', message)
                if len(nums) >= 2:
                    result = int(nums[0]) + int(nums[1])
                    return f"Great math question! 🧮 {nums[0]} + {nums[1]} = {result}! ✨"
            elif '-' in message or 'minus' in message:
                nums = re.findall(r'\d+', message)
                if len(nums) >= 2:
                    result = int(nums[0]) - int(nums[1])
                    return f"Nice subtraction! 🧮 {nums[0]} - {nums[1]} = {result}! ✨"
        except:
            pass
        return "I love math questions! Try asking me something like '5 + 3' or '10 - 4'! 🧮"
    
    def help_spelling(self, message):
        common_words = {
            'cat': 'C-A-T spells CAT! 🐱',
            'dog': 'D-O-G spells DOG! 🐶', 
            'sun': 'S-U-N spells SUN! ☀️',
            'ball': 'B-A-L-L spells BALL! ⚽',
            'book': 'B-O-O-K spells BOOK! 📚'
        }
        
        for word, spelling in common_words.items():
            if word in message:
                return f"Let me help you spell that! {spelling}"
        
        return "I can help you spell words! Try asking 'How do you spell cat?' or 'Spell dog for me!' 📝"
    
    def generate_story(self, message, grade_level):
        stories = {
            'lkg': [
                "🐱 Once upon a time, there was a little cat who loved to play with colorful balls! The cat learned all the colors: red, blue, green, and yellow! 🌈",
                "🌞 The happy sun woke up and said 'Good morning!' to all the animals. The birds sang, the dogs barked, and everyone was happy! 🎵",
                "🦋 In a magical garden, a butterfly met a friendly bee. They played hide and seek among the flowers and learned about shapes - circles, squares, and triangles! 🌸",
                "🚂 The little train went 'Choo-choo!' as it carried numbers 1, 2, 3, 4, 5 to Number Town. Each number had its own special house! 🏠",
                "🌙 At bedtime, the moon told all the animals a lullaby. The owl said 'Hoo!', the frog said 'Ribbit!', and everyone fell asleep peacefully! 😴"
            ],
            'ukg': [
                "📚 There was a smart student who loved making words! They put C-A-T together to spell CAT, and D-O-G to spell DOG! Soon they could spell many words! ✨",
                "🧮 In a magical land, numbers came alive! 2 + 3 became 5, and they all danced together in perfect harmony! Math was everywhere! 🎭",
                "🎪 At the circus, the clown juggled letters A, B, C while the elephant counted 1, 2, 3, 4! Everyone learned while having fun! 🎊",
                "🏰 Princess Vocabulary lived in Word Castle. She collected beautiful words like 'sparkle', 'giggle', and 'wonder' in her treasure chest! 💎",
                "🌊 Captain Addition sailed the Math Sea with his crew. They solved puzzles like 4+2=6 and 5+3=8 to find the treasure island! 🏴‍☠️"
            ],
            'prep': [
                "🔬 A young scientist discovered that plants need water and sunlight to grow. They conducted experiments and learned amazing facts about nature! 🌱",
                "📖 The brave explorer read many books and learned new vocabulary words like 'adventure', 'courage', and 'discovery'! Knowledge was their superpower! 🦸",
                "🚀 Astronaut Alex traveled to Planet Learning where math problems floated in space! 12+8=20, 15-7=8. Each solution opened a new galaxy! ⭐",
                "🏛️ In the Library of Wisdom, Detective Dictionary solved word mysteries. What does 'magnificent' mean? What rhymes with 'bright'? 🔍",
                "🌍 The Time Traveler visited ancient Egypt and learned about pyramids, then flew to the future to discover amazing inventions! History is everywhere! ⏰"
            ]
        }
        
        return random.choice(stories.get(grade_level, stories['lkg']))
    
    def generate_mini_quiz(self, grade_level):
        quizzes = {
            'lkg': [
                "🎯 Mini Quiz Time! What letter does 'Apple' start with? (Hint: It's the first letter of the alphabet!) 🍎",
                "🎯 Quick Question! What color is the sun? Think bright and warm! ☀️",
                "🎯 Fun Quiz! What sound does a cat make? Meow or Woof? 🐱",
                "🎯 Animal Quiz! Which animal has a long trunk? Elephant or Mouse? 🐘",
                "🎯 Counting Fun! How many fingers do you have on one hand? Count them! ✋",
                "🎯 Shape Game! What shape is a ball? Circle or Square? ⚽"
            ],
            'ukg': [
                "🎯 Brain Teaser! What is 3 + 2? Count on your fingers if you need to! ✋",
                "🎯 Word Challenge! How many letters are in the word 'CAT'? 📝",
                "🎯 Shape Quiz! How many sides does a triangle have? 🔺",
                "🎯 Math Magic! What comes after 7? Think of the next number! 🔢",
                "🎯 Body Parts! What do you use to see? Eyes or Ears? 👁️",
                "🎯 Word Building! What word do B-A-T letters make? 🦇"
            ],
            'prep': [
                "🎯 Math Challenge! What is 15 - 7? Show your working! 🧮",
                "🎯 Vocabulary Test! What does 'brave' mean? Think of a superhero! 🦸",
                "🎯 Science Question! What do plants need to grow? Think of two important things! 🌱",
                "🎯 Spelling Challenge! How do you spell the word for a large gray animal with big ears? 🐘",
                "🎯 Logic Puzzle! If you have 10 apples and eat 3, how many are left? 🍎",
                "🎯 Reading Quiz! What's the moral of 'The Tortoise and the Hare'? 🐢🐰"
            ]
        }
        
        return random.choice(quizzes.get(grade_level, quizzes['lkg']))
    
    def suggest_interactive_game(self, grade_level):
        games = {
            'lkg': [
                "🎮 Let's play 'Animal Sound Match'! I'll make a sound, you guess the animal! Ready? 'Moooo!' 🐄",
                "🎯 Color Hunt Game! Find something RED around you and tell me what it is! 🔴",
                "🎲 Counting Challenge! Count to 10 with me: 1, 2, 3... your turn! ✋",
                "🎪 Shape Detective! I spy with my little eye... something ROUND! Can you find it? ⭕",
                "🎨 Rainbow Game! Name all the colors you can see right now! I'll count them! 🌈"
            ],
            'ukg': [
                "🎮 Word Building Race! I'll give you letters: C-A-T. What word do they make? 🏃‍♂️",
                "🧩 Math Puzzle Time! If you have 3 cookies and get 2 more, how many total? 🍪",
                "🎯 Memory Challenge! I'll say 3 words: CAT, SUN, BALL. Can you repeat them? 🧠",
                "🎲 Pattern Game! What comes next: Circle, Square, Circle, Square, ___? 🔄",
                "🎪 Body Parts Simon Says! Touch your nose, then your ears! Can you do it? 👃👂"
            ],
            'prep': [
                "🎮 Story Chain Game! I start: 'Once upon a time, a brave knight...' Now you continue! ⚔️",
                "🧩 Math Mystery! Solve this: 24 ÷ 4 = ? Show me how you figured it out! 🔍",
                "🎯 Vocabulary Duel! I'll say a word, you give me a synonym! Ready? Word: 'Happy' 😊",
                "🎲 Science Quiz! Why do leaves change color in autumn? Give me your best guess! 🍂",
                "🎪 Riddle Time! I have keys but no locks, space but no room. What am I? 🤔"
            ]
        }
        return random.choice(games.get(grade_level, games['lkg']))
    
    def suggest_educational_video(self, grade_level):
        videos = {
            'lkg': [
                "📺 'Alphabet Adventure' - Watch letters come alive and dance! Each letter shows its sound and a fun picture! 🔤",
                "🎬 'Counting Carnival' - Join the number parade from 1 to 20! Numbers sing and play together! 🎪",
                "📹 'Color Magic Show' - See how colors mix to make new colors! Red + Yellow = Orange! 🎨",
                "🎥 'Animal Orchestra' - Listen to different animal sounds and learn what each animal says! 🎵",
                "📺 'Shape Safari' - Go on an adventure to find circles, squares, and triangles in the wild! 🦁"
            ],
            'ukg': [
                "📺 'Word Wizard Workshop' - Learn how letters combine to make magical words! Abracadabra! ✨",
                "🎬 'Math Superhero Academy' - Join Captain Addition and Subtraction Girl on number missions! 🦸‍♂️",
                "📹 'Memory Palace Adventures' - Train your brain with fun memory games and tricks! 🏰",
                "🎥 'Body Detective Show' - Explore how your amazing body works! Eyes, ears, hands, and more! 🔍",
                "📺 'Pattern Planet' - Discover patterns everywhere: in music, nature, and art! 🌍"
            ],
            'prep': [
                "📺 'Science Spectacular' - Explore volcanoes, space, and amazing experiments! 🌋🚀",
                "🎬 'Math Olympics' - Watch kids solve challenging problems and learn new strategies! 🏅",
                "📹 'Vocabulary Voyage' - Sail through seas of words and discover their meanings! ⛵",
                "🎥 'History Heroes' - Meet famous people from the past and learn their stories! 👑",
                "📺 'Reading Rainbow Express' - Journey through amazing books and stories! 🌈📚"
            ]
        }
        return random.choice(videos.get(grade_level, videos['lkg']))