days = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')
temperatures = (18, 21, 19, 24, 22, 17, 20)
try:
    replace = input('Enter your own seven temperatures? (y/N): ').strip().lower()
except EOFError:
    replace = 'n'
if replace == 'y':
    temperatures = []
    for day in days:
        while True:
            try:
                temperatures.append(int(input('%s temperature: ' % day)))
                break
            except ValueError:
                print('Enter a whole number.')

total = 0
highest = temperatures[0]
lowest = temperatures[0]
highest_day = days[0]
lowest_day = days[0]
for index in range(len(days)):
    temperature = temperatures[index]
    print('%s: %d°C' % (days[index], temperature))
    total += temperature
    if temperature > highest:
        highest = temperature
        highest_day = days[index]
    if temperature < lowest:
        lowest = temperature
        lowest_day = days[index]
average = total / len(temperatures)
warmer = 0
for temperature in temperatures:
    if temperature > average:
        warmer += 1
print('Average temperature: %.2f°C' % average)
print('Highest: %d°C on %s' % (highest, highest_day))
print('Lowest: %d°C on %s' % (lowest, lowest_day))
print('Days above average: %d' % warmer)
