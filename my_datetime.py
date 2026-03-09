import datetime

now = datetime.datetime.now()

print (now.year) #kuvab praeguse aasta (2026)
print (now.month) #kuvab praeguse kuu (1-12)
print(now.day) #kuvab kuupäeva (1-30)
print(now.hour) #kuvab tunnid (0-24)

weekday = now.strftime("%A")
print(weekday)