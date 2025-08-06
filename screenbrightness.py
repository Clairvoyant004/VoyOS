import screen_brightness_control as sbc

class SBC():
    def __init__(self):
        pass
    def get(self):
        br = sbc.get_brightness()
        print(f'Your device brightness is {br}%')
        self.run()
    def set(self):
        inp = input('What percentage?')
        sbc.set_brightness(int(inp))
        print(f'Already set to {inp}%')
        self.run()
    def run(self):
        inp = input(
            'Welcome to screen brightness control.\n 1. Get brightness level. \n 2. Set brightness level. \n 3. Exit. \n'
        )
        if inp == '1':
            self.get()
        elif inp == '2':
            self.set()
        elif inp == '3':
            exit
        else:
            print('Invalid command input')
            self.run()
    
sbcfunc = SBC()
sbcfunc.run()
