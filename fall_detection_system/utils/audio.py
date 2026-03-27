import os

def speak(message):
    os.system(f'espeak "{message}"')
