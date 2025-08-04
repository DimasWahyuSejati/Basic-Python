banyak = int(input("Berapa banyak data?"))

nama = []
umur = []

for i in range(0, banyak):
    print("Data ke {i}")
    input_nama = input("nama :")
    input_umur = int(input("umur :"))

    nama.append(input_nama)
    nama.append(input_umur)

print(nama)
print(umur)