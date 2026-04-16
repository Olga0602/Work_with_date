from datetime import datetime, timedelta


now_date = datetime.now() # текущее время

print(now_date)

print(now_date.date())
print(now_date.time())

my_date = datetime(2026,3,21,12,25)
print(my_date)
print(my_date.date())
print(my_date.time())

format_date = my_date.strftime("%d.%m.%y %H часов %S минут") # преобразует объект даты в строку
print(format_date)

text_date = "10-12-2025"
date_obj = datetime.strptime(text_date, "%d-%m-%Y") # преобразует строку в объект даты

print(date_obj.strftime("%A"))

# deadline = input("Введите срок сдачи (день.месяц.год): ")
# deadline_obj = datetime.strptime(deadline, "%d.%m.%Y")
# print(deadline_obj.strftime("%A"))

new_date = datetime(2026, 4, 10, 0, 0)
print(new_date - now_date)
future = now_date + timedelta(days = 7, hours = 2) # timedelta класс кот позволяет прибавить время
print(future)