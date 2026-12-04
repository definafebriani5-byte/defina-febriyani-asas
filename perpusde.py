KAPASITAS = 10
jumlah_buku = 0
TARIF_DENDA_PER_HARI = 2000

judul_buku = ['perahu kertas', 'miliea', '5 cm', 'laskar pelagi']
penulis_buku = ['pidi baiq', 'dwei lestari']
status_buku = ['tersedia', 'tersedia', 'tersedia', 'tersedia']
nama_peminjam = ['mariyam', 'riska']
batas_hari = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

pilihan = 0

while pilihan != 7:
    print('\n=== APLIKASI PERPUSTAKAAN MINI ===')
    print('1. Tambah Data Buku')
    print('2. Tampilkan Data Buku')
    print('3. Ubah Data Buku')
    print('4. Hapus Data Buku')
    print('5. Peminjaman Buku')
    print('6. Pengembalian Buku')
    print('7. Keluar')

    input_menu = input('Pilih menu (1-7): ').strip()
    if input_menu.isdigit():
        pilihan = int(input_menu)
    else:
        print('Masukkan angka 1 sampai 7.')
        continue

    if pilihan == 1:
        if jumlah_buku < KAPASITAS:
            judul_baru = input('Masukkan judul buku: ').strip()
            penulis_baru = input('Masukkan nama penulis: ').strip()
            if judul_baru != '' and penulis_baru != '':
                judul_buku[jumlah_buku] = judul_baru
                penulis_buku[jumlah_buku] = penulis_baru
                status_buku[jumlah_buku] = 'Tersedia'
                nama_peminjam[jumlah_buku] = ''
                batas_hari[jumlah_buku] = 0
                jumlah_buku = jumlah_buku + 1
                print('Buku berhasil ditambahkan dengan status Tersedia.')
            else:
                print('Judul dan penulis tidak boleh kosong.')
        else:
            print('Kapasitas penuh! Maksimal 10 buku.')

    elif pilihan == 2:
        if jumlah_buku == 0:
            print('Belum ada data buku.')
        else:
            print('\n--- DAFTAR BUKU ---')
            for i in range(jumlah_buku):
                info_pinjam = ''
                if status_buku[i] == 'Dipinjam':
                    info_pinjam = ' | Peminjam: ' + nama_peminjam[i] + ' | Batas: ' + str(batas_hari[i]) + ' hari'
                print(str(i + 1) + '. ' + judul_buku[i] + ' | Penulis: ' + penulis_buku[i] + ' | Status: ' + status_buku[i] + info_pinjam)

    elif pilihan == 3:
        if jumlah_buku == 0:
            print('Belum ada data buku untuk diubah.')
        else:
            for i in range(jumlah_buku):
                info_pinjam = ''
                if status_buku[i] == 'Dipinjam':
                    info_pinjam = ' | Peminjam: ' + nama_peminjam[i]
                print(str(i + 1) + '. ' + judul_buku[i] + ' | Penulis: ' + penulis_buku[i] + ' | Status: ' + status_buku[i] + info_pinjam)
            input_no = input('Masukkan nomor buku yang ingin diubah: ').strip()
            if input_no.isdigit():
                no = int(input_no)
                if no >= 1 and no <= jumlah_buku:
                    idx = no - 1
                    judul_baru = input('Masukkan judul baru: ').strip()
                    penulis_baru = input('Masukkan penulis baru: ').strip()
                    if judul_baru != '' and penulis_baru != '':
                        judul_buku[idx] = judul_baru
                        penulis_buku[idx] = penulis_baru
                        print('Data buku berhasil diubah. Status tetap: ' + status_buku[idx])
                    else:
                        print('Judul dan penulis tidak boleh kosong. Kembali ke menu utama.')
                else:
                    print('Data buku tidak ditemukan. Kembali ke menu utama.')
            else:
                print('Nomor buku harus berupa angka.')

    elif pilihan == 4:
        if jumlah_buku == 0:
            print('Belum ada data buku untuk dihapus.')
        else:
            for i in range(jumlah_buku):
                info_pinjam = ''
                if status_buku[i] == 'Dipinjam':
                    info_pinjam = ' | Peminjam: ' + nama_peminjam[i]
                print(str(i + 1) + '. ' + judul_buku[i] + ' | Penulis: ' + penulis_buku[i] + ' | Status: ' + status_buku[i] + info_pinjam)
            input_no = input('Masukkan nomor buku yang ingin dihapus: ').strip()
            if input_no.isdigit():
                no = int(input_no)
                if no >= 1 and no <= jumlah_buku:
                    idx = no - 1
                    if status_buku[idx] == 'Dipinjam':
                        print('Peringatan: Buku berstatus Dipinjam oleh ' + nama_peminjam[idx] + ' tidak boleh dihapus sebelum dikembalikan.')
                    else:
                        for i in range(idx, jumlah_buku - 1):
                            judul_buku[i] = judul_buku[i + 1]
                            penulis_buku[i] = penulis_buku[i + 1]
                            status_buku[i] = status_buku[i + 1]
                            nama_peminjam[i] = nama_peminjam[i + 1]
                            batas_hari[i] = batas_hari[i + 1]
                        judul_buku[jumlah_buku - 1] = ''
                        penulis_buku[jumlah_buku - 1] = ''
                        status_buku[jumlah_buku - 1] = ''
                        nama_peminjam[jumlah_buku - 1] = ''
                        batas_hari[jumlah_buku - 1] = 0
                        jumlah_buku = jumlah_buku - 1
                        print('Data buku berhasil dihapus.')
                else:
                    print('Data buku tidak ditemukan. Kembali ke menu utama.')
            else:
                print('Nomor buku harus berupa angka.')

    elif pilihan == 5:
        if jumlah_buku == 0:
            print('Belum ada data buku.')
        else:
            for i in range(jumlah_buku):
                info_pinjam = ''
                if status_buku[i] == 'Dipinjam':
                    info_pinjam = ' | Peminjam: ' + nama_peminjam[i] + ' | Batas: ' + str(batas_hari[i]) + ' hari'
                print(str(i + 1) + '. ' + judul_buku[i] + ' | Penulis: ' + penulis_buku[i] + ' | Status: ' + status_buku[i] + info_pinjam)
            input_no = input('Masukkan nomor buku yang ingin dipinjam: ').strip()
            if input_no.isdigit():
                no = int(input_no)
                if no >= 1 and no <= jumlah_buku:
                    idx = no - 1
                    if status_buku[idx] == 'Tersedia':
                        peminjam = input('Masukkan nama peminjam: ').strip()
                        input_batas = input('Masukkan batas waktu peminjaman (hari): ').strip()
                        if peminjam != '' and input_batas.isdigit():
                            lama_batas = int(input_batas)
                            if lama_batas > 0:
                                nama_peminjam[idx] = peminjam
                                batas_hari[idx] = lama_batas
                                status_buku[idx] = 'Dipinjam'
                                print('Buku berhasil dipinjam oleh ' + nama_peminjam[idx] + ' (batas ' + str(batas_hari[idx]) + ' hari).')
                            else:
                                print('Batas hari harus lebih dari 0.')
                        else:
                            print('Nama peminjam harus diisi dan batas hari harus berupa angka.')
                    else:
                        print('Buku tidak dapat dipinjam karena sedang berstatus Dipinjam oleh ' + nama_peminjam[idx] + '.')
                else:
                    print('Data buku tidak ditemukan. Kembali ke menu utama.')
            else:
                print('Nomor buku harus berupa angka.')

    elif pilihan == 6:
        if jumlah_buku == 0:
            print('Belum ada data buku.')
        else:
            for i in range(jumlah_buku):
                info_pinjam = ''
                if status_buku[i] == 'Dipinjam':
                    info_pinjam = ' | Peminjam: ' + nama_peminjam[i] + ' | Batas: ' + str(batas_hari[i]) + ' hari'
                print(str(i + 1) + '. ' + judul_buku[i] + ' | Status: ' + status_buku[i] + info_pinjam)
            input_no = input('Masukkan nomor buku yang ingin dikembalikan: ').strip()
            if input_no.isdigit():
                no = int(input_no)
                if no >= 1 and no <= jumlah_buku:
                    idx = no - 1
                    if status_buku[idx] == 'Dipinjam':
                        peminjam_kembali = nama_peminjam[idx]
                        input_hari = input('Dikembalikan pada hari ke berapa?: ').strip()
                        if input_hari.isdigit():
                            hari_kembali = int(input_hari)
                            if hari_kembali > batas_hari[idx]:
                                telat = hari_kembali - batas_hari[idx]
                                denda = telat * TARIF_DENDA_PER_HARI
                                print('Peminjam ' + peminjam_kembali + ' terlambat ' + str(telat) + ' hari! Denda: Rp' + str(denda))
                            else:
                                print('Peminjam ' + peminjam_kembali + ' mengembalikan tepat waktu. Tidak ada denda.')

                            status_buku[idx] = 'Tersedia'
                            nama_peminjam[idx] = ''
                            batas_hari[idx] = 0
                            print('Buku berhasil dikembalikan. Status sekarang: Tersedia.')
                        else:
                            print('Input hari harus berupa angka.')
                    else:
                        print('Buku tidak sedang dipinjam (status sudah Tersedia).')
                else:
                    print('Data buku tidak ditemukan. Kembali ke menu utama.')
            else:
                print('Nomor buku harus berupa angka.')

    elif pilihan == 7:
        print('Terima kasih telah menggunakan Aplikasi Perpustakaan Mini.')

    else:
        print('Pilihan menu tidak valid. Silakan pilih 1 sampai 7.')