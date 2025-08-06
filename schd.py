import schedule
import time

class Scheduler():
    def __init__(self):
        pass

    def sec(self,task,period = 1):
        period = int(period)
        inp = input('Are you scheduling this for everyday or once?\n 1. One-day(Default). \n 2. Everyday')
        if inp == '2':
            schedule.every(period).seconds.do(task)
            print(task)
            while True:
                schedule.run_pending()
                time.sleep(1)
        elif inp == '1':
            schedule.every(period).seconds.do(task)
            print(task)
            schedule.run_pending()
        else:
            print('Invalid command option.')
            self.sec()
        
    def min(self,task,period = 1):
        period = int(period)
        inp = input('Are you scheduling this for everyday or once?\n 1. One-day(Default). \n 2. Everyday')
        if inp == '2':
            schedule.every(period).minutes.do(task)
            print(task + time.time())
            while True:
                schedule.run_pending()
                time.sleep(1)
        elif inp == '1':
            schedule.every(period).minutes.do(task)
            print(task + time.time())
            schedule.run_pending()
        else:
            print('Invalid command option.')
            self.min()
        
    def hour(self,task,period = 1):
        period = int(period)
        inp = input('Are you scheduling this for everyday or once?\n 1. One-day(Default). \n 2. Everyday')
        if inp == '2':
            schedule.every(period).hours.do(task)
            print(task + time.time())
            while True:
                schedule.run_pending()
                time.sleep(1)
        elif inp == '1':
            schedule.every(period).hours.do(task)
            print(task + time.time())
            schedule.run_pending()
        else:
            print('Invalid command option.')
            self.hour()
    
    def pTime(self,task,period = '12:00'):
        inp = input('Are you scheduling this for everyday or once?\n 1. One-day(Default). \n 2. Everyday')
        if inp == '2':
            schedule.every().day.at(period).do(task)
            print(task + time.time())
            while True:
                schedule.run_pending()
                time.sleep(1)
        elif inp == '1':
            schedule.every().day.at(period).do(task)
            print(task + time.time())
            schedule.run_pending()
        else:
            print('Invalid command option.')
            self.pTime()

    def run(self):
        print('Welcome to scheduler. Type what you want to be reminded and the specific time.')
        inp1 = input('What do you want to be reminded?\n')
        inp2 = input('What time? \n 1. Seconds?\n2. Minutes?\n3. Hours?\n4. Particular Hour?(24-hour format)\n5. Exit\n')
        def statement():
            #print(inp1)
            return inp1

        if inp2 == '1':
            ninp = input('How many seconds? Leave empty for 1')
            self.sec(statement,ninp)
        elif inp2 == '2':
            ninp = input('How many minutes? Leave empty for 1')
            self.min(statement,ninp)
        elif inp2 == '3':
            ninp = input('How many hours? Leave empty for 1')
            self.hour(statement, ninp)
        elif inp2 == '4':
            ninp = input('What hour? Write in figures e.g. 1AM,2PM,6AM,7:30AM. Leave empty for 12AM')
            if len(ninp) == 3:
                tper = ninp[-3:-1]
                print(tper)
                tper = tper.upper()
                if tper == 'AM':
                    time = ninp[0]
                    ntime = time + ':00'
                    self.pTime(statement,ntime)
                elif tper == 'PM':
                    time = ninp[0]
                    time = int(time)
                    time = time +12
                    newt = str(time)
                    ntime = newt + ':00'
                    self.pTime(statement,ntime)
                else:
                    print('Can not understand this time frame.')
                    self.run()
            elif len(ninp) == 4:
                tper = ninp[-3:-1]
                tper = tper.upper()
                if tper == 'AM':
                    time = ninp[0:2]
                    ntime = time + ':00'
                    self.pTime(statement,ntime)
                elif tper == 'PM':
                    time = ninp[0:2]
                    time = int(time)
                    time = time +12
                    newt = str(time)
                    ntime = newt + ':00'
                    self.pTime(statement,ntime)
                else:
                    print('Can not understand this time frame.')
                    self.run()
            elif len(ninp) == 6:
                tper = ninp[-3:-1]
                tper = tper.upper()
                if tper == 'AM':
                    time1 = ninp[0]
                    time2 = ninp[2]
                    time3 = ninp[3]
                    ntime = time1 + ':' + time2 + time3
                    self.pTime(statement, ntime)
                elif tper == 'PM':
                    time1 = ninp[0]
                    time2 = ninp[2]
                    time3 = ninp[3]
                    ntime1 = int(time1)
                    ntime1 = ntime1 + 12
                    newtime1 = str(ntime1)
                    ntime = newtime1 + ':' + time2 + time3
                    self.pTime(statement, ntime)
                else:
                    print('Can not understand this time frame.')
                    self.run()
            else:
                print('Recheck your time frame.')
                self.run()




schedule_function = Scheduler()
schedule_function.run()
                





