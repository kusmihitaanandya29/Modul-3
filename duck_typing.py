# a. Buat dua class berbeda (Laptop, Smartphone) dengan method nyalakan().
class Laptop:
    """Kelas Laptop dengan method nyalakan() yang spesifik."""
    def nyalakan(self):
        return "Laptop menyala: Selamat datang di Windows."

class Smartphone:
    """Kelas Smartphone dengan method nyalakan() yang spesifik."""
    def nyalakan(self):
        return "Smartphone menyala: Menampilkan logo Android."

# b. Buat fungsi tes_nyala(obj) yang memanggil method nyalakan().
def tes_nyala(obj):
    """
    Fungsi ini mendemonstrasikan Duck Typing.
    Ia hanya peduli apakah objek (obj) memiliki method nyalakan(),
    bukan dari kelas mana objek itu berasal.
    """
    print(obj.nyalakan())

# c. Demonstrasikan duck typing dengan memanggil fungsi tersebut untuk kedua objek.
print("--- Demonstrasi Duck Typing ---")

# Instansiasi objek
laptop_saya = Laptop()
hp_saya = Smartphone()

# Memanggil fungsi yang sama (tes_nyala) untuk objek yang berbeda
print("Pengujian Laptop:")
tes_nyala(laptop_saya)

print("\nPengujian Smartphone:")
tes_nyala(hp_saya)

print("-------------------------------")