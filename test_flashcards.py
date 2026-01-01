#!/usr/bin/env python3

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend'))

from app import FLASHCARDS

print("=== FLASHCARDS DATA TEST ===")
print()

for grade in ['lkg', 'ukg', 'prep']:
    print(f"{grade.upper()} Grade:")
    if grade in FLASHCARDS:
        for topic, cards in FLASHCARDS[grade].items():
            print(f"  {topic}: {len(cards)} cards")
            if cards:
                print(f"    Sample: {list(cards[0].keys())}")
        print()
    else:
        print(f"  No data found for {grade}")
        print()

print("=== API ENDPOINTS TEST ===")
print("Available endpoints:")
print("- GET /api/flashcards/lkg/alphabet")
print("- GET /api/flashcards/ukg/word_formation") 
print("- GET /api/flashcards/prep/arithmetic")
print()

# Test specific flashcard data
print("=== SAMPLE FLASHCARD DATA ===")
if 'lkg' in FLASHCARDS and 'alphabet' in FLASHCARDS['lkg']:
    sample_card = FLASHCARDS['lkg']['alphabet'][0]
    print("LKG Alphabet Sample:")
    for key, value in sample_card.items():
        print(f"  {key}: {str(value)[:50]}")
    print()

if 'ukg' in FLASHCARDS and 'word_formation' in FLASHCARDS['ukg']:
    sample_card = FLASHCARDS['ukg']['word_formation'][0]
    print("UKG Word Formation Sample:")
    for key, value in sample_card.items():
        print(f"  {key}: {str(value)[:50]}")
    print()

if 'prep' in FLASHCARDS and 'arithmetic' in FLASHCARDS['prep']:
    sample_card = FLASHCARDS['prep']['arithmetic'][0]
    print("Prep Arithmetic Sample:")
    for key, value in sample_card.items():
        print(f"  {key}: {str(value)[:50]}")