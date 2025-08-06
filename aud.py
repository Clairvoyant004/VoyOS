import pyaudio, wave, os,signal,sys


class AudioSys():
    def __init__(self):
        self.FORMAT = pyaudio.paInt16
        self.CHANNELS = 1
        self.RATE = 44100
        self.CHUNK = 1024
        self.DEFAULT_FILENAME = 'recorded_audio.wav'
        self.audio = pyaudio.PyAudio()
        self.frames = []

    def record_audio(self):
        global frames
        frames = []

        stream = self.audio.open(format=self.FORMAT, channels=self.CHANNELS, rate=self.RATE,input=True, frames_per_buffer=self.CHUNK)
        print('Recording....press CTRL+C to stop.')

        try:
            while True:
                frames.append(stream.read(self.CHUNK))
        except KeyboardInterrupt:
            print('\n Stopping recording...Saving file.')
            stream.stop_stream()
            stream.close()
            self.save_audio(self.DEFAULT_FILENAME)
            sys.exit(0)

    def save_audio(self,filename):
        with wave.open(filename, 'wb') as wf:
            wf.setnchannels(self.CHANNELS)
            wf.setsampwidth(self.audio.get_sample_size(self.FORMAT))
            wf.setframerate(self.RATE)
            wf.writeframes(b''.join(frames))
            print(f'Audio saved as {filename}')

    def play_audio(self,filename):
        if not os.path.exists(filename):
            print(f'Error: File {filename} not found!')
            return
        try:
            with wave.open(filename, 'rb') as wf:
                stream = self.audio.open(format=self.audio.get_format_from_width(wf.getsampwidth()),
                channels = wf.getnchannels(),
                rate = wf.getframerate(),
                output=True)
                print(f'Playing "{filename}"...')
                data = wf.readframes(self.CHUNK)
                while data:
                    stream.write(data)
                    data = wf.readframes(self.CHUNK)
                    stream.stop_stream()
                    stream.close()
                print('Playback Finished')
        except Exception as e:
            print(f'Error playing audio:{e}')

    def run(self):
        while True:
            inp = input('Welcome to Audio.\n 1. Record.\n 2. Play.\n3.Exit')
            if inp == '1':
                self.record_audio()
            elif inp == '2':
                filename = input('Enter the audio file name (or press Enter to play the recorded file)').strip()
                filename = filename if filename else self.DEFAULT_FILENAME
                self.play_audio(filename)
            elif inp == '3':
                print('Exiting...')
                exit
            else:
                print('Invalid Syntax')
                self.run()



audiosystem = AudioSys()
audiosystem.run()
                
        
