s = input("jinnsni kiriting(masalan ayol yoki erkak): ")
a = int(input("yoshni kiriting:"))

if s == "erkak":
    if a <= 60 and a < 120:
        print("siz nafaqa yoshida siz bobojon")
    else:
        print("siz nafaqa yoshida emasiz")
elif s == "ayol":
    if a >= 55 and a < 120:
        print("siz nafaqa yoshida siz buvijon")
    else:
        print('siz nafaqa yosha emasiz')
elif a > 120:
    print("siz notogri malumat kirgazdingiz")
else:
    print("siz nimanidir hato kirtingiz yahshilab qarang")