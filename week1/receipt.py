
name = input('Enter your name: ')
name = name.strip().title()
bill = float(input('Enter bill amount: '))
tip = int(input('Enter tip percent: '))
people = int(input('Enter number of people: '))


if people < 1:
    print('Error: people can\'t be less than 1!')

elif bill < 0:
    print('Restaurant bill cannot be less than 0')

elif tip < 0:
    print('Tip percentage cannot be less than 0')

else:
    total = bill + (bill * tip / 100)
    print(f'Hi, {name}! Total with {tip}% tip: {total:.2f}. '
          f'Each of {people} people pays: {total / people:.2f}')
