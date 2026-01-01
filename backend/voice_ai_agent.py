import json
import random

class VoiceAIAgent:
    def __init__(self):
        self.voice_commands = {
            'lkg': {
                'alphabet': ['Say A for Apple', 'What letter is this?', 'Repeat after me: A'],
                'numbers': ['Count with me: 1, 2, 3', 'How many do you see?', 'Say the number'],
                'colors': ['What color is this?', 'Say red like me', 'Name this color']
            },
            'ukg': {
                'words': ['Spell this word', 'Say each letter', 'What word is this?'],
                'math': ['Solve this problem', 'Count and tell me', 'What is the answer?'],
                'shapes': ['Name this shape', 'How many sides?', 'What shape do you see?']
            },
            'prep': {
                'reading': ['Read this sentence', 'What does this mean?', 'Pronounce this word'],
                'science': ['Explain what you see', 'Why does this happen?', 'What do you think?'],
                'vocabulary': ['Use this word in a sentence', 'What is the opposite?', 'Define this word']
            }
        }

    def create_voice_interaction(self, content, grade, topic):
        commands = self.voice_commands.get(grade, {}).get(topic, ['Tell me about this'])
        
        return {
            'prompt': random.choice(commands),
            'expected_response': content,
            'hints': self.get_voice_hints(grade),
            'encouragement': self.get_voice_encouragement(grade),
            'retry_prompts': ['Try again!', 'You can do it!', 'One more time!']
        }

    def get_voice_hints(self, grade):
        hints = {
            'lkg': ['Listen carefully', 'Say it slowly', 'Use your voice'],
            'ukg': ['Think about it', 'Sound it out', 'Take your time'],
            'prep': ['Break it down', 'Think step by step', 'Use what you know']
        }
        return hints.get(grade, hints['lkg'])

    def get_voice_encouragement(self, grade):
        encouragement = {
            'lkg': ['Good try! 🌟', 'You\'re learning! 🎈', 'Keep going! 🚀'],
            'ukg': ['Nice work! 🏆', 'Getting better! 💪', 'Almost there! ⭐'],
            'prep': ['Excellent effort! 🎯', 'Great thinking! 🧠', 'Well reasoned! 💎']
        }
        return encouragement.get(grade, encouragement['lkg'])

    def process_voice_input(self, audio_data, expected_answer):
        # Simplified voice processing simulation
        confidence_score = random.uniform(0.7, 1.0)
        
        return {
            'recognized_text': expected_answer,  # Simplified
            'confidence': confidence_score,
            'feedback': 'Great pronunciation!' if confidence_score > 0.8 else 'Try speaking clearer',
            'success': confidence_score > 0.7
        }