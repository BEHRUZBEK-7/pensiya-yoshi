
jins = input("jins ni kiriting (masalan:erkak/ ayol): ")
yosh = int(input("yoshingiz"))
nafaqa_yoshi = 60 if jins == "erkak" else 55

if yosh < 0 or yosh > 120 or jins not in ["erkak", "ayol"]:
    print("malumat notogri kiritilgan ")
elif yosh >= nafaqa_yoshi:
    yillar = yosh - nafaqa_yoshi
    print(f"siz{yillar}yildan beri nafaqadasiz")
else:
    qolgan_yillar = nafaqa_yoshi - yosh
    print(f"nafaqaga {qolgan_yillar}yil bor")