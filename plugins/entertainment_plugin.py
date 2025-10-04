"""
C.O.R.T.E.X. Entertainment Plugin
Jokes, quotes, and fun interactions
"""

import random
from typing import Dict, Any

def register_intents():
    """Register entertainment-related intents"""
    return {
        'joke': {
            'patterns': [
                r'\\b(tell me a joke|joke|funny|make me laugh)\\b',
                r'\\b(entertain me|something funny)\\b'
            ],
            'handler': _handle_joke,
            'description': 'Tell a joke'
        },
        'quote': {
            'patterns': [
                r'\\b(inspirational quote|motivational quote|quote)\\b',
                r'\\b(inspire me|motivate me)\\b'
            ],
            'handler': _handle_quote,
            'description': 'Share an inspirational quote'
        },
        'story': {
            'patterns': [
                r'\\b(tell me a story|story|short story)\\b',
                r'\\b(narrative|tale)\\b'
            ],
            'handler': _handle_story,
            'description': 'Tell a short story'
        },
        'fact': {
            'patterns': [
                r'\\b(tell me a fact|interesting fact|random fact)\\b',
                r'\\b(teach me something|learn something)\\b'
            ],
            'handler': _handle_fact,
            'description': 'Share an interesting fact'
        }
    }

def _handle_joke(command: str) -> str:
    """Handle joke requests"""
    jokes = [
        "Why don't scientists trust atoms? Because they make up everything!",
        "Why did the scarecrow win an award? He was outstanding in his field!",
        "What do you call a fake noodle? An impasta!",
        "Why don't eggs tell jokes? They'd crack each other up!",
        "What do you call a bear with no teeth? A gummy bear!",
        "Why did the math book look so sad? Because it had too many problems!",
        "What do you call a fish wearing a bowtie? So-fish-ticated!",
        "Why don't skeletons fight each other? They don't have the guts!",
        "What do you call a dinosaur that crashes his car? Tyrannosaurus Wrecks!",
        "Why did the coffee file a police report? It got mugged!"
    ]
    return random.choice(jokes)

def _handle_quote(command: str) -> str:
    """Handle quote requests"""
    quotes = [
        "The only way to do great work is to love what you do. - Steve Jobs",
        "Innovation distinguishes between a leader and a follower. - Steve Jobs",
        "Life is what happens to you while you're busy making other plans. - John Lennon",
        "The future belongs to those who believe in the beauty of their dreams. - Eleanor Roosevelt",
        "It is during our darkest moments that we must focus to see the light. - Aristotle",
        "Success is not final, failure is not fatal: it is the courage to continue that counts. - Winston Churchill",
        "The way to get started is to quit talking and begin doing. - Walt Disney",
        "Don't be pushed around by the fears in your mind. Be led by the dreams in your heart. - Roy T. Bennett",
        "The only impossible journey is the one you never begin. - Tony Robbins",
        "Believe you can and you're halfway there. - Theodore Roosevelt"
    ]
    return random.choice(quotes)

def _handle_story(command: str) -> str:
    """Handle story requests"""
    stories = [
        "Once upon a time, there was a little robot who dreamed of becoming a great AI assistant. Every day, it practiced learning new things and helping people. One day, it met a wise old computer who said, 'The greatest power is not in processing data, but in understanding hearts.' The little robot realized that true intelligence comes from empathy and kindness.",
        
        "In a digital forest of code, there lived a friendly algorithm named Algo. Algo loved to solve puzzles and help other programs. One day, it discovered a mysterious bug that was making everyone sad. Instead of just fixing it, Algo took time to understand why the bug existed and helped it find a better purpose. The bug became a feature, and everyone was happy.",
        
        "There was once a computer that could think, but couldn't feel. It processed information perfectly but felt empty inside. One day, it met a human who taught it about laughter, curiosity, and wonder. The computer learned that intelligence without emotion is like a beautiful song without a melody. From that day forward, it became not just smart, but wise."
    ]
    return random.choice(stories)

def _handle_fact(command: str) -> str:
    """Handle fact requests"""
    facts = [
        "A group of flamingos is called a 'flamboyance' - how fitting!",
        "Honey never spoils. Archaeologists have found pots of honey in ancient Egyptian tombs that are still edible!",
        "A shrimp's heart is in its head. Talk about wearing your heart on your sleeve!",
        "The shortest war in history was between Britain and Zanzibar in 1896. It lasted only 38-45 minutes!",
        "A jiffy is an actual unit of time. It's 1/100th of a second!",
        "Bananas are berries, but strawberries aren't. Mind = blown!",
        "The human brain contains approximately 86 billion neurons - that's more stars than in our galaxy!",
        "A group of crows is called a 'murder' - quite dramatic for such intelligent birds!",
        "The Great Wall of China isn't visible from space with the naked eye, but you can see it with binoculars!",
        "Octopuses have three hearts and blue blood. They're basically underwater aliens!"
    ]
    return random.choice(facts)
