#AUTO vẽ đồ họa (dùng thư viện matplotlib)
import matplotlib.pyplot as plt
import numpy as np

print("trọn kiểu phương trình")
print("1. y = ax")
print("2. y = ax + b")
print("3. y = ax^2 + b")
print("4. custom")
print("5. ax^m + by^m = c")
kieu = input("trọn kiểu: ")
kieu = int(kieu)

# y = ax
def yax(a, A):
    x = [i for i in range(-10, 11)]
    y = [a*i for i in x]
    plt.axhline(0, color="black", linewidth=2)
    plt.axvline(0, color="black", linewidth=2)
    plt.plot(x, y, color="blue", label="x = " + A + "y")
    plt.title("Đồ thị y = " + A + "x")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()
    plt.grid(True)
    plt.show()

# y = ax + b

def yaxb(a, b, A, B):
    x = [i for i in range(-10, 11)]
    y = [i*a + b for i in x]
    plt.axhline(0, color="black", linewidth=2)
    plt.axvline(0, color="black", linewidth=2)
    plt.plot(x, y, color="blue", label="y = " + A + "x + " + B)
    plt.title("Đồ thị y = " + A + "x + " + B)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()
    plt.grid(True)
    plt.show()

# y = ax^3 + b

def yaxxb(a, b, A, B):
    x = [i for i in range(-10, 11)]
    y = [i**a + b for i in x]
    plt.axhline(0, color="black", linewidth=2)
    plt.axvline(0, color="black", linewidth=2)
    plt.plot(x, y, color="blue", label="y = " + A + "x^2 + " + B)
    plt.tilte("đồ thị y = " + A + "x^2 + " + B)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()
    plt.grid(True)
    plt.show

# y = ax^3 + b
def custom(a, b, A, B, sm, SM):
    x = [i for i in range(-10, 11)]
    y = [a * (i ** sm) + b for i in x]
    plt.axhline(0, color="black", linewidth=2)
    plt.axvline(0, color="black", linewidth=2)
    plt.plot(x, y, color="blue", label="y = " + A + "x" + "^" + SM + " " + B)
    plt.title("đồ thị y = " + A + "x" + "^" + SM + " " + B)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()
    plt.grid(True)
    plt.show()

# ax^m + by^n = c
def customa(a, b, m, n, c):
    x = np.linspace(-10, 10, 400)
    y_pos = ((c - a * (x ** m)) / b) ** (1/n)
    y_neg = -y_pos

    plt.axhline(0, color="black", linewidth=1)
    plt.axvline(0, color="black", linewidth=1)

    plt.plot(x, y_pos, "b", label=f"{a}x^{m} + {b}y^{n} = {c}")
    if n % 2 == 0:
        plt.plot(x, y_neg, "b")

    plt.title(f"Đồ thị: {a}x^{m} + {b}y^{n} = {c}")
    plt.xlabel("x"); plt.ylabel("y")
    plt.legend(); plt.grid(True)
    plt.show()

if (kieu == 1):
    a = input("hệ số a là: ")
    a = int(a)
    A = str(a)
    yax(a, A)

elif (kieu == 2):
    a = input("hệ số a là: ")
    b = input("hệ số b là: ")
    A = str(a)
    B = str(b)
    a = int(a)
    b = int(b)
    yaxb(a, b, A, B)

elif (kieu == 3):
    a = input("hệ số a là: ")
    b = input("hệ số b là: ")
    A = str(a)
    B = str(b)
    a = int(a)
    b = int(b)
    yaxxb(a, b, A, B)

elif (kieu == 4):
    sm_str = input("Số mũ là: ")
    a_str = input("Hệ số a là: ")
    b_str = input("Hệ số b là: ")

    sm = int(sm_str)
    a = int(a_str)
    b = int(b_str)

    custom(a, b, a_str, b_str, sm, sm_str)

elif (kieu == 5):
    a_str = input("Hệ số a là: ")
    sm_str = input("Số mũ 1 là: ")
    b_str = input("Hệ số b là: ")
    smn_str = input("Số mũ 2 là: ")
    c_str = input("Hệ số c là: ")
    smm = int(sm_str)
    a = int(a_str)
    b = int(b_str)
    smn = int(smn_str)
    c = int(c_str)
    customa(a, b, smm, smn, c)
else:
    print("lỗi")
