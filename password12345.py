import random

length = input("Сколько символов должен быть пароль? ")
length = int(length)

letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
digits = "0123456789"
symbols = "!@#$%^&*()"

all_chars = letters + digits + symbols
password = ""

for i in range(length):
    password = password + random.choice(all_chars)

print("Твой пароль:", password)