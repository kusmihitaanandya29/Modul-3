# a. Buat class Penulis dengan atribut nama.
class Penulis:
    def __init__(self, nama):
        self.nama = nama
    
    def get_nama(self):
        return self.nama

# b. Buat class Buku yang memiliki Penulis (composition).
class Buku:
    def __init__(self, judul, penulis):
        self.judul = judul
        # Composition: Atribut self.penulis adalah objek dari class Penulis
        self.penulis = penulis

    def info(self):
        """Method untuk menampilkan informasi buku dan penulis."""
        # c. Demonstrasikan cara mengakses data penulis dari objek buku.
        nama_penulis = self.penulis.get_nama()
        
        return (f"Buku: {self.judul}\n"
                f"Penulis: {nama_penulis}")

# --- Instansiasi dan Demonstrasi ---

# 1. Buat objek Penulis (komponen)
penulis_budi = Penulis("Pramoedya Ananta Toer")

# 2. Buat objek Buku, dan masukkan objek Penulis ke dalamnya (komposisi)
buku_baru = Buku("Bumi Manusia", penulis_budi)

# Memanggil method info() pada objek buku
print("--- Demonstrasi Komposisi ---")
print(buku_baru.info())

# Akses langsung (opsional, untuk demonstrasi)
print(f"\nAkses Langsung Nama Penulis dari Objek Buku:\n{buku_baru.penulis.nama}")
print("-----------------------------")