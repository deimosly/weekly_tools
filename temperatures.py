days = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')
temperatures = [18, 20, 16, 22, 19, 24, 21]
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
for index in range(len(days)):
    print('%s: %d°C' % (days[index], temperatures[index]))
average = sum(temperatures) / len(temperatures)
highest = max(temperatures)
lowest = min(temperatures)
warmer = sum(1 for temperature in temperatures if temperature > average)
print('Average temperature: %.2f°C' % average)
print('Highest: %d°C on %s' % (highest, days[temperatures.index(highest)]))
print('Lowest: %d°C on %s' % (lowest, days[temperatures.index(lowest)]))
print('Days warmer than average:', warmer)
