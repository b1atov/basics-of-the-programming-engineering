prev = int(input())  
cur = int(input()) 

if cur >= prev:
    used = cur - prev
else:
    used = cur + 10000 - prev

cost = 21000  

if used > 300:
    cost += (min(used, 600) - 300) * 60
if used > 600:
    cost += (min(used, 800) - 600) * 40
if used > 800:
    cost += (used - 800) * 25 #!!!!!!!центы

cost_dollars = ((cost + 5) // 10) / 100

if used > 0:
    avg = cost_dollars / used
else:
    avg = 0

print("Предыдущее Текущее Использовано К оплате Ср. цена m^3")
print(prev, cur, used, f"{cost_dollars:.2f}", f"{avg:.2f}")