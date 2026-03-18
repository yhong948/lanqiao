from datetime import date, timedelta
start=date(2022,1,1)
end=date(2022,12,31)
cur=start
runday=[1,11,21,31]
count=0
t=timedelta(days=1)
while cur<end:
    if cur.isoweekday()==6 or cur.isoweekday()==7:
        count+=1
    else:
        if cur.day in runday:
            count+=1
    cur+=t
print(count)
