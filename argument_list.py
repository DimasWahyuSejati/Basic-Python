# def jumlahkan(satu, dua, tiga):
#     total = satu + dua + tiga
#     print(f"total {[satu, dua, tiga]} = {total}")

# jumlahkan(1000, 3.5, 4)

def jumlahkan(*list_angka):
    total = 0
    for angka in list_angka:
        total = total + angka
    print(f"total {[list_angka]} = {total}")

jumlahkan(1000, 0.75, 4.555, 1)