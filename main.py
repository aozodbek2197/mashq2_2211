import random

# 1
print(random.randint(1, 6))

# 2
print(random.randint(1000, 9999))

# 3
print(random.sample(['a', 'b', 'c', 'd', 'e', 'f'], 2))

# 4
son = random.randint(0, 100)
print(son, "juft" if son % 2 == 0 else "toq")

# 5
print(''.join(random.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(10)))

# 6
son = random.randint(1, 100)
print(son)
if son > 50:
    print("katta")

# 7
print("heads" if random.random() < 0.5 else "tails")

# 8
son = random.randint(1, 20)
print(son, "3 ga bo'linadi" if son % 3 == 0 else "bo'linmaydi")

# 9
ranglar = ['qizil', 'yashil', 'ko\'k', 'sariq', 'qora']
tanlangan = random.choice(ranglar)
ranglar.remove(tanlangan)
print("Tanlangan:", tanlangan)
print("Qolganlar:", ranglar)

# 10
son = random.randint(1, 1000)
print(son, "ning kvadrati =", son ** 2)
