# Program Decision Tree Sederhana
# Presensi Mahasiswa

data_mahasiswa = [
    {
        "nama": "Andi",
        "kehadiran": "Tinggi",
        "tugas": "Lengkap"
    },
    {
        "nama": "Budi",
        "kehadiran": "Rendah",
        "tugas": "Tidak Lengkap"
    },
    {
        "nama": "Citra",
        "kehadiran": "Tinggi",
        "tugas": "Tidak Lengkap"
    },
    {
        "nama": "Deni",
        "kehadiran": "Rendah",
        "tugas": "Lengkap"
    },

    # Data mahasiswa baru
    {
        "nama": "Eka",
        "kehadiran": "Tinggi",
        "tugas": "Lengkap"
    },

    # Data mahasiswa baru tambahan
    {
        "nama": "Farhan",
        "kehadiran": "Rendah",
        "tugas": "Lengkap"
    }
]

print("=" * 55)
print("     SISTEM PRESENSI MAHASISWA")
print("=" * 55)

jumlah_aktif = 0
jumlah_tidak_aktif = 0
jumlah_disiplin = 0

for mhs in data_mahasiswa:

    # Decision Tree IF ELSE
    if mhs["kehadiran"] == "Tinggi":
        status = "Aktif"
        jumlah_aktif += 1
    else:
        status = "Tidak Aktif"
        jumlah_tidak_aktif += 1

    # Keterangan tambahan
    if mhs["kehadiran"] == "Tinggi" and mhs["tugas"] == "Lengkap":
        keterangan = "Mahasiswa Disiplin"
        jumlah_disiplin += 1
    else:
        keterangan = "-"

    # Fitur tambahan baru
    # Menentukan mahasiswa rajin mengerjakan tugas
    if mhs["tugas"] == "Lengkap":
        tugas_status = "Rajin Mengerjakan Tugas"
    else:
        tugas_status = "Perlu Meningkatkan Tugas"

    # Output
    print(f"Nama              : {mhs['nama']}")
    print(f"Kehadiran         : {mhs['kehadiran']}")
    print(f"Tugas             : {mhs['tugas']}")
    print(f"Status            : {status}")
    print(f"Keterangan        : {keterangan}")
    print(f"Penilaian Tugas   : {tugas_status}")
    print("-" * 55)

# Statistik tambahan
print("\nSTATISTIK MAHASISWA")
print("=" * 55)
print(f"Jumlah Mahasiswa Aktif        : {jumlah_aktif}")
print(f"Jumlah Mahasiswa Tidak Aktif  : {jumlah_tidak_aktif}")
print(f"Jumlah Mahasiswa Disiplin     : {jumlah_disiplin}")