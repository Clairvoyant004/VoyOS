import psutil 

class System_Information():
    def __init__(self):
        pass

    def get_cpu_usage(self):
        cpu_usage = psutil.cpu_percent()
        print(f'CPU Usage:{cpu_usage}%')
        self.run()
    
    def get_memory(self):
        cpu_memory = psutil.virtual_memory().percent
        print(f'Memory Usage:{cpu_memory}%')
        self.run()
    
    def run(self):
        inp = input('Welcome to System Information and Control. \n 1. Get CPU Usage. \n 2. Get Memory Usage. \n 3. Exit \n')
        if inp == '1':
            self.get_cpu_usage()
        elif inp == '2':
            self.get_memory()
        elif inp == '3':
            exit
        else:
            print('Invalid command input')
            self.run()

system_info = System_Information()
system_info.run()