#Q7. Time converter
# Take total seconds as input and convert them into hours, minutes and seconds. Example: 3665 seconds = 1 hour, 1 minute, 5 seconds.

total_seconds = int(input("Enter Total Seconds :" ))

hours = total_seconds //  3600 
remaining = total_seconds % 3600 
minutes = remaining // 60
seconds = remaining % 60

print (hours,minutes,seconds)
