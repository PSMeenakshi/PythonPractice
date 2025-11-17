Marks = {'Alice' : 74 , 'Bob' : 83 , 'Carol' : 68}

while True:
    print('Enter your name to check your marks(blank to quit)')
    name = input()
    if name == '':
        break
    if name in Marks:
        print(str(Marks[name]) + ' is the marks obtained by you')
    else:
        print('your name does not exist')
        
