
labirent = [
    [2, 0, 1, 0, 0],
    [1, 0, 1, 0, 1],
    [0, 0, 0, 0, 1],
    [1, 1, 0, 1, 0],
    [0, 0, 1, 0, 3]
]

x = 0
y = 0
hamle = 0

def labirenti_yazdir(harita, oyuncu_x, oyuncu_y):
    print()
    for i in range(5):
        satir = ""
        for j in range(5):
            if i == oyuncu_x and j == oyuncu_y:
                satir += "P "
            elif harita[i][j] == 1:
                satir += "# "
            elif harita[i][j] == 3:
                satir += "C "
            else:
                satir += ". "
        print(satir.strip())
    print()

while True:
    labirenti_yazdir(labirent, x, y)

    if labirent[x][y] == 3:
        print(f"Tebrikler! Cikisi {hamle} hamlede buldunuz.")
        break

    print("W: Yukari\nS: Asagi\nA: Sol\nD: Sag")
    hareket = input("Hareket: ").strip().upper()

    yeni_x = x
    yeni_y = y

    if hareket == "W":
        yeni_x -= 1
    elif hareket == "S":
        yeni_x += 1
    elif hareket == "A":
        yeni_y -= 1
    elif hareket == "D":
        yeni_y += 1
    else:
        print("Gecersiz tus! Sadece W, A, S, D kullanin.")
        continue

    if yeni_x < 0 or yeni_x >= 5 or yeni_y < 0 or yeni_y >= 5:
        print("Sinir disina cikamazsiniz!")
        continue

    if labirent[yeni_x][yeni_y] == 1:
        print("Duvara carptiniz! Buradan gecemezsiniz.")
        continue

    labirent[x][y] = 0
    x = yeni_x
    y = yeni_y
    hamle += 1
