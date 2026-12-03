import time 
import datetime

now =datetime.datetime.now()
print("Current Date and Time :",now)
print("Current Year :",now.year)
print("Month of the year :",now.strftime("%B"))
print("Week Number :",now.strftime("%U"))
print("Week Day of the week :",now.strftime("%A"))
print("Day of the Year :",now.strftime("%j"))
print("Day of Month :",now.day)
print("Day of week :",now.weekday())








