import pygame
from gtts import gTTS
import os

class SpeechReader:
    def __init__(self, filename):
        self.filename = filename
        self.text = self.read_file()
        self.create_audio()

    def read_file(self):
        with open(self.filename, 'r') as file:
            return file.read()

    def create_audio(self):
        tts = gTTS(self.text, lang='en')
        tts.save('output.mp3')

    def play_audio(self):
        pygame.mixer.init()
        pygame.mixer.music.load('output.mp3')
        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)

if __name__ == "__main__":
    pygame.init()
    
    # Replace 'your_file.txt' with the path to your text file
    speech_reader = SpeechReader('registeration/words.txt')
    speech_reader.play_audio()
    pygame.quit()
    os.remove('output.mp3')
