#Birthday Database

birthdays = {'Hayagreeva' : 'Jul 27' , 'Meenakshi' : 'Mar 17' , 'Suhas' : 'Jul 03'}

while True:
    print('Enter your name:(Blank to quit)')
    name = input()
    if name == '':
        break
    if name in birthdays:
        print(birthdays[name] + ' is the birthday of ' + name)
    else:
        print('I do not have the birthday of ' + name)
        print('When is their birthday')
        bday=input()
        birthdays[name] = bday
        print('Database updated')
