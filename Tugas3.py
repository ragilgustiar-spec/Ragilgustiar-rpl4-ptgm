suhu_cuaca = float(input("masukan suhu cuaca :"))

if suhu_cuaca <25:
 suhu = "dingin"
elif suhu_cuaca >25-30:
 suhu ="normal"
elif suhu_cuaca >30:
 suhu ="panas"

print("hasil suhu ruangan :",suhu)
