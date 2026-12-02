days = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday')
temperatures = [18, 20, 16, 22, 19, 24, 21]
for index in range(len(days)):
    print('%s: %d' % (days[index], temperatures[index]))
average = sum(temperatures) / len(temperatures)
highest = max(temperatures)
lowest = min(temperatures)
warmer = sum(1 for temperature in temperatures if temperature > average)
print('Average: %.2f' % average)
print('Highest: %d on %s' % (highest, days[temperatures.index(highest)]))
print('Lowest: %d on %s' % (lowest, days[temperatures.index(lowest)]))
print('Days warmer than average:', warmer)
