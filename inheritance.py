class Person:
    # b. Buat class Person dengan atribut nama dan umur.
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur

    def info(self):
        return f"Nama: {self.nama}, Umur: {self.umur} tahun"

class Mahasiswa(Person):
    # c. Buat class Mahasiswa yang mewarisi Person, tambahkan atribut nim.
    def __init__(self, nama, umur, nim):
        # d. Gunakan super() untuk inisialisasi atribut dari parent class.
        super().__init__(nama, umur)
        self.nim = nim

    # Menimpa (override) metode info() dari Person untuk menambahkan detail NIM
    def info(self):
        # Perhatikan: {self.nama} dan {self.umur} diambil dari kelas Person
        return f"Mahasiswa: {self.nama} ({self.nim}), Umur: {self.umur} tahun"

# e. Instansiasi objek dan panggil method info().

# Instansiasi objek dari kelas induk (Person)
p = Person("Ainun Aziza", 19,)

# Instansiasi objek dari kelas anak (Mahasiswa)
m = Mahasiswa("Helwina Nur", 20, "2104001")

# Memanggil method info()
print(p.info())
print(m.info())