import random
import json
from datetime import datetime

class VisualAIAgent:
    def __init__(self):
        self.default_grade = 'lkg'
        self.character_prompts = {
            'lkg': ['Bear Friend', 'Magic Unicorn', 'Happy Frog'],
            'ukg': ['Super Hero', 'Wise Wizard', 'Gentle Dragon'],
            'prep': ['Space Explorer', 'Scientist', 'Book Wizard']
        }
        
        self.visual_styles = {
            'cute': {'colors': ['#FFB6C1', '#87CEEB', '#98FB98'], 'symbols': ['smile', 'star', 'heart']},
            'adventure': {'colors': ['#FF6347', '#32CD32', '#4169E1'], 'symbols': ['bolt', 'target', 'trophy']},
            'magical': {'colors': ['#9370DB', '#FF69B4', '#00CED1'], 'symbols': ['sparkle', 'rainbow', 'magic']}
        }

        self.topic_grade_fallbacks = {
            'alphabet': 'lkg',
            'numbers': 'lkg',
            'colors': 'lkg',
            'animals': 'ukg'
        }

        self.feedback_messages = {
            'lkg': ['Great job!', 'You did it!', 'Amazing!'],
            'ukg': ['Excellent work!', 'Keep going!', 'Fantastic!'],
            'prep': ['Outstanding!', 'Well done!', 'Perfect!']
        }

    def generate_character_illustration(self, grade, topic):
        grade_key = self._resolve_grade(grade, topic)
        character = random.choice(self.character_prompts[grade_key])
        style = random.choice(list(self.visual_styles.keys()))
        colors = self.visual_styles[style]['colors']
        
        # Generate SVG illustration
        svg_content = self.create_svg_character(character, topic, colors[0])
        
        return {
            'character': character,
            'style': style,
            'primary_color': random.choice(colors),
            'animation': 'bounce' if grade_key == 'lkg' else 'pulse',
            'svg_illustration': svg_content,
            'interactive_elements': self.get_interactive_elements(topic),
            'sound_effects': self.get_sound_effects(topic)
        }
    
    def create_svg_character(self, character, topic, color):
        # Simple SVG character based on type
        if 'Bear' in character:
            return f'<svg width="120" height="120" viewBox="0 0 120 120"><circle cx="60" cy="60" r="40" fill="{color}" stroke="#333" stroke-width="2"/><circle cx="45" cy="45" r="8" fill="#333"/><circle cx="75" cy="45" r="8" fill="#333"/><path d="M50 70 Q60 80 70 70" stroke="#333" stroke-width="3" fill="none"/><circle cx="30" cy="30" r="15" fill="{color}" stroke="#333" stroke-width="2"/><circle cx="90" cy="30" r="15" fill="{color}" stroke="#333" stroke-width="2"/></svg>'
        elif 'Hero' in character:
            return f'<svg width="120" height="120" viewBox="0 0 120 120"><rect x="40" y="20" width="40" height="60" fill="{color}" stroke="#333" stroke-width="2" rx="20"/><circle cx="60" cy="35" r="15" fill="#FFE4B5" stroke="#333" stroke-width="2"/><circle cx="55" cy="30" r="3" fill="#333"/><circle cx="65" cy="30" r="3" fill="#333"/><path d="M55 40 Q60 45 65 40" stroke="#333" stroke-width="2" fill="none"/><rect x="50" y="15" width="20" height="10" fill="#FF0000" rx="5"/></svg>'
        else:
            return f'<svg width="120" height="120" viewBox="0 0 120 120"><circle cx="60" cy="60" r="35" fill="{color}" stroke="#333" stroke-width="2"/><circle cx="50" cy="50" r="5" fill="#333"/><circle cx="70" cy="50" r="5" fill="#333"/><path d="M50 70 Q60 75 70 70" stroke="#333" stroke-width="2" fill="none"/></svg>'
    
    def get_interactive_elements(self, topic):
        topic_key = self._sanitize_topic(topic)
        elements = {
            'alphabet': ['Letter tracing', 'Sound buttons', 'Word matching'],
            'numbers': ['Counting dots', 'Number line', 'Math puzzles'],
            'colors': ['Color mixer', 'Paint palette', 'Rainbow maker'],
            'animals': ['Sound effects', 'Habitat matching', 'Animal facts'],
            'fruits': ['Fruit sorting', 'Color match', 'Taste quiz'],
            'shapes': ['Shape tracing', 'Puzzle builder', 'Shadow match']
        }
        return elements.get(topic_key, ['Interactive learning', 'Fun activities', 'Educational games'])
    
    def get_sound_effects(self, topic):
        topic_key = self._sanitize_topic(topic)
        sounds = {
            'alphabet': ['letter-sound', 'phonics', 'word-pronunciation'],
            'numbers': ['counting-sound', 'number-chant', 'math-jingle'],
            'colors': ['color-song', 'rainbow-melody', 'paint-splash'],
            'animals': ['animal-sounds', 'nature-ambience', 'farm-sounds'],
            'fruits': ['fruit-crunch', 'juicy-pop', 'orchard-breeze'],
            'shapes': ['shape-click', 'geometry-chime', 'pattern-beat']
        }
        return sounds.get(topic_key, ['educational-chime', 'success-sound', 'interaction-beep'])

    def create_interactive_prompt(self, content, grade):
        animations = ['wiggle', 'glow', 'bounce', 'shake']
        sounds = ['ding', 'chime', 'pop', 'whoosh']
        
        return {
            'text': content,
            'animation': random.choice(animations),
            'sound': random.choice(sounds),
            'visual_cue': self.get_visual_cue(grade),
            'interaction_type': 'tap_to_continue'
        }

    def get_visual_cue(self, grade):
        cues = {
            'lkg': ['Tap me!', 'Touch here!', 'Click me!'],
            'ukg': ['Click to learn!', 'Tap for fun!', 'Press here!'],
            'prep': ['Interactive zone!', 'Explore here!', 'Discover more!']
        }
        return random.choice(cues[self._safe_grade(grade)])

    def generate_drag_drop_game(self, items, grade):
        grade_key = self._safe_grade(grade)
        return {
            'type': 'drag_drop',
            'items': [{'id': i, 'content': item, 'zone': f'zone_{i % 3}'} for i, item in enumerate(items)],
            'zones': [f'zone_{i}' for i in range(3)],
            'feedback': self.get_feedback_messages(grade_key),
            'success_animation': 'celebration'
        }

    def create_voice_prompt(self, text, grade):
        grade_key = self._safe_grade(grade)
        voice_settings = {
            'lkg': {'speed': 0.8, 'pitch': 'high', 'tone': 'cheerful'},
            'ukg': {'speed': 0.9, 'pitch': 'medium', 'tone': 'encouraging'},
            'prep': {'speed': 1.0, 'pitch': 'normal', 'tone': 'supportive'}
        }
        
        return {
            'text': text,
            'settings': voice_settings[grade_key],
            'character_voice': random.choice(self.character_prompts[grade_key]),
            'background_music': 'soft_melody'
        }

    def get_feedback_messages(self, grade):
        return self.feedback_messages[self._safe_grade(grade)]

    def generate_matching_game(self, pairs, grade):
        grade_key = self._safe_grade(grade)
        return {
            'type': 'matching',
            'pairs': pairs,
            'layout': 'grid_4x4' if grade_key == 'prep' else 'grid_3x3',
            'flip_animation': 'card_flip',
            'match_effect': 'sparkle',
            'mismatch_effect': 'shake'
        }

    def _resolve_grade(self, grade, topic):
        if grade in self.character_prompts:
            return grade

        sanitized_topic = self._sanitize_topic(topic)
        if sanitized_topic in self.topic_grade_fallbacks:
            return self.topic_grade_fallbacks[sanitized_topic]

        return self.default_grade

    def _safe_grade(self, grade):
        return grade if grade in self.character_prompts else self.default_grade

    def _sanitize_topic(self, topic):
        if not isinstance(topic, str):
            return ''
        return topic.strip().lower()