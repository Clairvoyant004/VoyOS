'''
from cal import call_instance

class VoyOS():
    def __init__(self):
        pass

    def run(self):
        choice = input(
            'Welcome to VoyOS.\n 1. Calendar  \n'
        )
        if choice == '1':
            call_instance.run
        else:
            print('rerun')

if __name__ == "__main__":

    operating_system = VoyOS()
    operating_system.run()
'''