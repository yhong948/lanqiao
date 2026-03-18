from datetime import date,timedelta
start=date(2000,1,1)
end=date(2024,4,13)
count=0
current=start
t=timedelta(days=1)
trans={'0':13,'1':1,'2':2,'3':3,'4':5,'5':4,'6':4,'7':2,'8':2,'9':2}
while current<end:
    date_str=current.strftime('%Y%m%d')
    number=0
    for char in date_str:
        number+=trans[char]
    if number>50:
        count+=1
    current+=t
print(count)