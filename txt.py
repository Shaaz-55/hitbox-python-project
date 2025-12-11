num = 1
for p in range(2, 8):
    for q in range(1, p):
        if p % q != 0:
            num += (p + q)
        print(p + num - q, end=" ")