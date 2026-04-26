class Komputer:
    def __init__(self, merk, processor, ram_gb):
        self.merk = merk
        self.processor = processor
        self.ram_gb = ram_gb

    def info_spesifikasi(self):
        print(f"Merk: {self.merk}")
        print(f"Processor: {self.processor}")
        print(f"RAM: {self.ram_gb} GB")

    def jalankan_aplikasi(self, nama_aplikasi):
        print(f"{self.merk} menjalankan aplikasi: {nama_aplikasi}...")

    # Simulasi Overloading dengan Default Argument
    def upgrade_ram(self, tambahan_gb, tipe_ram="DDR4"):
        self.ram_gb += tambahan_gb
        print(f"RAM {self.merk} diupgrade sebesar {tambahan_gb} GB (Tipe: {tipe_ram}).")
        print(f"Total RAM sekarang: {self.ram_gb} GB.")

class Laptop(Komputer):
    def __init__(self, merk, processor, ram_gb, ukuran_layar_inch, berat_kg):
        # Inisialisasi bagian Komputer menggunakan super()
        super().__init__(merk, processor, ram_gb)
        self.ukuran_layar_inch = ukuran_layar_inch
        self.berat_kg = berat_kg

    # Override metode info_spesifikasi
    def info_spesifikasi(self):
        super().info_spesifikasi()
        print(f"Ukuran Layar: {self.ukuran_layar_inch} inch")
        print(f"Berat: {self.berat_kg} Kg")

class Desktop(Komputer):
    def __init__(self, merk, processor, ram_gb, jenis_casing, monitor_external):
        # Inisialisasi bagian Komputer menggunakan super()
        super().__init__(merk, processor, ram_gb)
        self.jenis_casing = jenis_casing
        self.monitor_external = monitor_external

    # Override metode info_spesifikasi
    def info_spesifikasi(self):
        super().info_spesifikasi()
        print(f"Jenis Casing: {self.jenis_casing}")
        status_monitor = "Ya" if self.monitor_external else "Tidak"
        print(f"Monitor External: {status_monitor}")

# --- Fungsi yang memanfaatkan polimorfisme ---
def cetak_semua_spesifikasi(daftar_komputer):
    print("\n" + "="*30)
    print("DAFTAR SPESIFIKASI KOMPUTER")
    print("="*30)
    for komputer in daftar_komputer:
        komputer.info_spesifikasi()
        print("-" * 20)

# --- Kode Utama ---
if __name__ == "__main__":
    # Membuat objek Laptop dan Desktop
    laptop_pro = Laptop("MacBook Pro", "M3 Max", 32, 14.2, 1.6)
    desktop_gaming = Desktop("ROG Strix", "Intel i9-14900K", 64, "Tower", True)

    # Memasukkan objek ke dalam list
    koleksi_perangkat = [laptop_pro, desktop_gaming]

    # Demonstrasi Polimorfisme
    cetak_semua_spesifikasi(koleksi_perangkat)

    # Demonstrasi Simulasi Overloading
    print("\n--- Demonstrasi Upgrade RAM ---")

    # Panggilan tanpa argumen tipe_ram (menggunakan default "DDR4")
    desktop_gaming.upgrade_ram(16)

    print()

    # Panggilan dengan argumen tipe_ram spesifik
    laptop_pro.upgrade_ram(32, "LPDDR5X")