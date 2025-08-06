import pyttsx3,os,re
'''
engine = pyttsx3.init()

voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)
engine.say('Send me some console money.')
engine.setProperty('rate', 200)
engine.setProperty('volume', 0.9)
engine.runAndWait()
'''
class Text():
    def __init__(self):
        self.engine = pyttsx3.init()
        self.voices = self.engine.getProperty('voices')

    def save(self, word):
        name = input('Name of file to save it to?')
        if name != '':
            self.engine.save_to_file(word, name+'.mp3')
        else:
            self.engine.save_to_file(word, 'output.mp3')
    
    def run(self):
        inp1 = input('What is the word? \n')
        inp2 = input('Choose your voice. \n 1. Male(Default) \n 2. Female \n')
        inp3 = input('Change speed?2x?3x?4x Leave empty for default \n')
        inp4 = input('Change volume? Leave empty for default \n')
        inp5 = input('Save?\n 1. Yes \n 2. No \n')

        if inp2 == '1':
            self.engine.setProperty('voice', self.voices[0].id)
        elif inp2 == '2':
            self.engine.setProperty('voice', self.voices[1].id)
        else:
            print('Voice option not available')
            self.run()
        
        if len(inp3) > 1:
            inp3 = int(inp3)
            inp3 = inp3 * 100
            self.engine.setProperty('rate', inp3)
        else:
            self.engine.setProperty('rate', 100)

        if len(inp4) > 1:
            inp4 = int(inp4)
            inp4 = inp4 / 100
            self.engine.setProperty('volume', inp4)
        else:
            self.engine.setProperty('volume', 0.5)

        if inp5 == '1':
            self.save(inp1)
        else:
            self.engine.say(inp1)
        
        self.engine.say(inp1)
        self.engine.runAndWait()

    
text_to_speech = Text()
text_to_speech.run()


