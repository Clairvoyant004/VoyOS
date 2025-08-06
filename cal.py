import calendar,datetime

class CAL():
    def __init__(self):
        pass
    def getall(self):
        for i in range(1970, datetime.datetime.now().year):
            thecal = calendar.calendar(i + 1)
            print(thecal)
        self.run()
    
    def get_this_year(self):
        thisyear = datetime.datetime.now().year
        print(calendar.calendar(thisyear))
        self.run()

    def a_year(self):
        yinp = int(input('Which year?'))
        print(calendar.calendar(yinp))
        self.run()

    def get_two_years(self):
        in1 = int(input('Year One?'))
        in2 = int(input('Year Two?'))
        for i in range(in1, in2):
            print(calendar.calendar(i + 1))
        self.run()

    def run(self):
        inp = input('Welcome to calendar. \n 1. Get all years. \n 2. Get for this year. \n 3. Get for a particular year. \n 4. Get between two years range. \n 5. Exit. \n ')
        if inp == '1':
            self.getall()
        elif inp == '2':
            self.get_this_year()
        elif inp == '3':
            self.a_year()
        elif inp == '4':
            self.get_two_years()
        elif inp == '5':
            exit
        else:
            print('Invalid command input.')
            self.run()



call_instance = CAL()
call_instance.run()