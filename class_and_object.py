class Kampus:
    pass

class Mahasiswa:
    pass


kampus1 = Kampus()
kampus2 = Kampus()

print(type(kampus1))
print(type(kampus2))

mahasiswa1 = Mahasiswa()
mahasiswa2 = Mahasiswa()

print(type(mahasiswa1))
print(type(mahasiswa2))

mahasiswa1.nim = 123456
mahasiswa1.nama = "Arya"

print(mahasiswa1.nim)
print(mahasiswa1.nama)

mahasiswa2.nim = 654321
mahasiswa2.nama = "Budi"

print(mahasiswa2.nim)
print(mahasiswa2.nama)
