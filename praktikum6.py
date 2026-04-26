# --- Definisi Kelas Burung, Elang, Pipit ---
class Burung:
    def __init__(self, nama):
        self.nama = nama

    def terbang(self):
        print(f"{self.nama} terbang dengan cara umum.")

    def bersuara(self):
        print(f"{self.nama} mengeluarkan suara burung.")

class Elang(Burung):
    def __init__(self, nama, rentang_sayap):
        super().__init__(nama)
        self.rentang_sayap = rentang_sayap

    # Override
    def terbang(self):
        print(f"{self.nama} terbang tinggi melayang di angkasa.")

    # Override
    def bersuara(self):
        print(f"{self.nama} berteriak nyaring!")

    # Metode khusus Elang
    def berburu(self):
        print(f"{self.nama} sedang mencari mangsa dari ketinggian.")

class Pipit(Burung):
    def __init__(self, nama, warna_bulu):
        super().__init__(nama)
        self.warna_bulu = warna_bulu

    # Override
    def terbang(self):
        print(f"{self.nama} terbang cepat di antara pepohonan.")

    # Override
    def bersuara(self):
        print(f"{self.nama} berkicau merdu: Cit cit!")

    # Metode khusus Pipit
    def membangun_sarang(self):
        print(f"{self.nama} sedang mengumpulkan ranting untuk sarang.")

# --- Fungsi yang memanfaatkan polimorfisme DAN isinstance() ---
def interaksi_dengan_burung(burung):
    nama_kelas = type(burung).__name__
    nama_objek = getattr(burung, 'nama', 'Objek tidak dikenal')

    print(f"\n--- Berinteraksi dengan {nama_kelas}: {nama_objek} ---")

    # Cek apakah objek adalah instance dari Burung atau turunannya
    if isinstance(burung, Burung):
        # Perilaku polimorfik dasar (memanggil metode override)
        burung.terbang()
        burung.bersuara()

        # Menambahkan perilaku spesifik berdasarkan tipe turunan
        if isinstance(burung, Elang):
            print("-> Ini adalah Elang!")
            burung.berburu()  # Panggil metode khusus Elang
        elif isinstance(burung, Pipit):
            print("-> Ini adalah Pipit!")
            burung.membangun_sarang()  # Panggil metode khusus Pipit
        else:
            # Hanya Burung generik, bukan turunan spesifik yang dikenali
            print("-> Ini adalah burung jenis umum (bukan Elang/Pipit).")
    else:
        # Jika objek BUKAN instance Burung sama sekali
        print("-> Objek ini bukan termasuk jenis Burung.")

    print("-" * 25)

# --- Kode Utama ---
if __name__ == "__main__":
    elang_sumatra = Elang("Elang Sumatra", 1.8)
    pipit_rumah = Pipit("Pipit Rumah", "Abu-abu")
    merak = Burung("Merak")  # Contoh Burung lain (induk)
    kucing_tetangga = "Meong"  # Objek non-burung

    koleksi_makhluk = [elang_sumatra, pipit_rumah, merak, kucing_tetangga]

    for makhluk in koleksi_makhluk:
        interaksi_dengan_burung(makhluk)