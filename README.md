# defina-febriyani-asas

**Nama:** Defina Febriyani
**Kelas:** 10-PpLg
**Absen:** 13

## Deskripsi Aplikasi
Aplikasi Perpustakaan Mini adalah program interaktif berbasis terminal yang dirancang untuk mengelola data koleksi buku sekaligus menangani alur peminjaman dan pengembalian secara terstruktur.
Program berjalan dalam perulangan menu utama (pilihan 1 sampai 7) dengan validasi input agar tetap stabil saat pengguna memasukkan karakter yang bukan angka atau mengosongkan isian penting.
Untuk menyimpan data, program memanfaatkan beberapa *list* paralel (`judul_buku`, `penulis_buku`, `status_buku`, `nama_peminjam`, dan `batas_hari`) yang dibatasi oleh kapasitas maksimal 10 buku (`KAPASITAS = 10`).
Setiap entri buku saling terhubung melalui posisi indeks yang sama sehingga penambahan, pengubahan, pergeseran saat penghapusan, maupun peresetan data ketika buku dikembalikan tetap terjaga sinkronisasinya.
Selain itu, program juga menerapkan aturan peminjaman dan pengembalian yang jelas, termasuk pelarangan menghapus buku yang sedang dipinjam serta perhitungan denda keterlambatan otomatis sebesar Rp2.000 per hari (`TARIF_DENDA_PER_HARI = 2000`) apabila hari pengembalian melewati batas hari yang telah ditetapkan.

## perpusde,py

### 1. Menu Utama

Menampilkan halaman beranda aplikasi setelah masuk sebagai penjaga dengan sapaan *"Halo penjaga, apa yang ingin kamu lakukan"* serta pilihan navigasi utama berupa **tambah data buku**, **Tampilkan data buku**, **ubah data buku**, **Hapus data buku**, **Pinjam buku**, dan **Kembalikan buku**.

![](login.jpeg)

### 2. Tambah Data Buku

Menampilkan formulir pengisian data buku baru yang mencakup kolom **Judul buku**, **Pengarang**, **tahun**, dan **Jumlah**, dilengkapi pesan peringatan kuning *"Data harus lengkap"* sebagai validasi serta tombol **Batal** dan **Simpan**.

![](perpustakaan%20mini.jpeg)

### 3. Ubah Data Buku

Diwakili pada tampilan daftar/pencarian buku yang memiliki tombol aksi **ubah** (ikon pensil) di setiap entri buku, sehingga pengguna dapat memilih buku tertentu untuk diperbarui datanya.

![](tambah%20datbuku.jpeg)


### 4. Hapus Data Buku

Diwakili pada tampilan daftar/pencarian buku yang menyediakan tombol **hapus** (ikon tempat sampah berwarna merah) pada setiap buku, lengkap dengan indikator status (**Tersedia** atau **dipinjam**) untuk membedakan buku yang siap dihapus dan yang sedang dipinjam.

![](cari%20buku.jpeg)

### 5. Peminjaman Buku

Menampilkan bagian atas halaman transaksi sirkulasi untuk memproses peminjaman dengan kolom **Pilih buku** (contoh: *"Laskar pelangi - Tersedia"*), **Nama Peminjam**, **Tanggal pinjam**, dan **Tanggal kembali**, serta peringatan kuning *"buku sedang dipinjam"* bila buku sudah terpakai

![](cari%20uku.jpeg)

### 6. Pengembalian Buku

Menampilkan bagian bawah halaman transaksi sirkulasi berupa **Daftar Pinjaman aktif** (contoh buku *"perahu"* oleh *"dewi lestari"*), informasi **cek denda** (misalnya `Rp 0`), dan tombol merah **kembalikan** untuk memproses pengembalian buku.

![](pinjam.jpeg)

##usecase
Diagram use case Sistem Perpustakaan Mini menggambarkan alur interaksi antara dua aktor utama—yaitu Penjaga dan Peminjam—dengan berbagai fitur layanan di dalam sistem. Penjaga berperan dalam mengelola menu utama serta administrasi data buku (menambah, menampilkan, mengubah, dan menghapus data), sementara Peminjam berperan dalam melihat menu utama, meminjam buku, mengembalikan buku, dan keluar dari aplikasi. Diagram ini juga menunjukkan relasi include (proses yang selalu dijalankan sebagai bagian dari use case utama) dan extend (kondisi tambahan/percabangan saat kondisi tertentu terjadi).

![](depintut.drawio.png)

##Output
![](1.jpeg)
![](2.jpeg)
![](3.jpeg)
![](4.jpeg)
![](5.jpeg)
![](6.jpeg)
![](7.jpeg)

##kesimpulan
Secara keseluruhan, proyek Aplikasi Perpustakaan Mini berhasil menyatukan perancangan diagram use case, desain mockup antarmuka, dan logika pemrograman dasar ke dalam satu studi kasus yang utuh dan mudah dipahami, mulai dari pengelolaan data buku (CRUD), validasi input dan status ketersediaan (Tersedia atau Dipinjam), pembatasan kapasitas serta larangan menghapus buku yang sedang dipinjam, hingga perhitungan denda keterlambatan Rp2.000 per hari; di samping itu, penyusunan dokumentasi ini juga menyoroti beberapa bagian yang masih perlu dirapikan ke depannya—seperti menyelaraskan konsistensi data awal pada kode, memperbaiki penulisan teks maupun label pada mockup dan diagram use case, serta menyamakan detail antarmuka dengan alur program—sehingga menjadi bekal latihan yang kuat sebelum naik ke struktur data atau sistem yang lebih lanjut.



