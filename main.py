import random

charset = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
qtd_char = int(input("Digite a quantidade de caracteres que deseja na senha \n"))

password = ""
random.seed(15)
for i in range(qtd_char):
    char = random.choice(charset)
    password += char

print(password)