class ValidatorInput:
    def validasi_angka(self, nilai):
        """Memastikan input adalah numerik dan bernilai positif (digunakan reusable)."""
        try:
            angka = float(nilai)
            if angka < 0:
                return False
            return True
        except ValueError:
            return False 


class DatabaseHandler:
    def __init__(self):
        self.riwayat = []

    def simpan_hasil(self, pendapatan, pengeluaran, pajak):
        """Menyimpan hasil perhitungan ke dalam list (simulasi database)."""
        data = {
            'pendapatan': pendapatan, 
            'pengeluaran': pengeluaran, 
            'pajak': pajak
        }
        self.riwayat.append(data)
        print(f"[Database] Hasil disimpan: {data}")

    def get_riwayat(self):
        """Mengambil riwayat perhitungan sebelumnya."""
        return self.riwayat


class KalkulatorPajak:
    def __init__(self):
        self.validator = ValidatorInput()
        self.db = DatabaseHandler()
        self.tarif_umkm = 0.005  

    def hitung_pajak(self, pendapatan_str, pengeluaran_str):
        if not self.validator.validasi_angka(pendapatan_str):
            return "Error: Pendapatan harus berupa angka positif."
        
        if not self.validator.validasi_angka(pengeluaran_str):
            return "Error: Pengeluaran harus berupa angka positif."

        pendapatan = float(pendapatan_str)
        pengeluaran = float(pengeluaran_str)

        pajak = pendapatan * self.tarif_umkm

        self.db.simpan_hasil(pendapatan, pengeluaran, pajak)
        return pajak

    def ambil_riwayat_pajak(self):
        """Metode jembatan (controller) untuk mengambil data dari DatabaseHandler."""
        return self.db.get_riwayat()


class FormulirInputUI:
    def __init__(self):
        self.kalkulator = KalkulatorPajak()

    def tampilkan_form(self):
        print("\n=== APLIKASI KALKULATOR PAJAK UMKM ===")
        print("1. Hitung Pajak Baru")
        print("2. Lihat Riwayat")
        print("0. Keluar")
        pilihan = input("Pilih menu: ")

        if pilihan == '1':
            pendapatan = input("Masukkan Pendapatan Kotor sebulan : Rp ")
            pengeluaran = input("Masukkan Pengeluaran sebulan      : Rp ")
            
            hasil = self.kalkulator.hitung_pajak(pendapatan, pengeluaran)
            
            if isinstance(hasil, str):
                print(f"\n[GAGAL] {hasil}")
            else:
                print(f"\n[SUKSES] Pajak yang harus dibayar Rp {hasil:,.2f}")

        elif pilihan == '2':
            riwayat_data = self.kalkulator.ambil_riwayat_pajak()
            
            print("\n=== RIWAYAT PERHITUNGAN PAJAK ===")
            if not riwayat_data:
                print("Belum ada riwayat perhitungan.")
            else:
                for idx, data in enumerate(riwayat_data, 1):
                    print(f"{idx}. Pendapatan : Rp {data['pendapatan']:,.2f} | "
                          f"Pengeluaran: Rp {data['pengeluaran']:,.2f} | "
                          f"Pajak: Rp {data['pajak']:,.2f}")
                          
        return pilihan


if __name__ == "__main__":
    ui = FormulirInputUI()
    while True:
        pilihan = ui.tampilkan_form()
        if pilihan == '0':
            print("Program selesai.")
            break