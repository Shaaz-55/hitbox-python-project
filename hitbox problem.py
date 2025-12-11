bullet = list(map(int,input().split()))
enemy = list(map(int,input().split()))

x = bullet[0]
y = bullet[1]

x1 = enemy[0]
w = enemy[2]
y1 = enemy[1]
h = enemy[3]
if x1<=x<=(w+x1) and y1<=y<=(h+y1):
    print("HIT")
else:
    print("MISS")
