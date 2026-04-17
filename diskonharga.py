def hrg(a, b):
    if b == "yes":
        return a - (a * 0.1)
    else:
        return a

x = float(input("masukkan harga: "))
y = input("pakai diskon? ")

z = hrg(x, y)
print("hasil:", z)