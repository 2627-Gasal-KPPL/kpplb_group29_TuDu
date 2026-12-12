# Use Case: TuDu

![Use case diagram](use_case_diagram.png)

## UC1: Add Task
- **Aktor:** User
- **Requirement:** R1, R2, R7, R8, R9
- **Langkah utama:**
  1. User memasukkan judul tugas dan deadline dengan format `YYYY-MM-DD`.
  2. Aplikasi memeriksa judul dan deadline.
  3. Aplikasi menyimpan tugas baru ke file JSON.
  4. Aplikasi menampilkan pesan bahwa tugas berhasil ditambahkan.
- **Input salah:**
  - Judul kosong: aplikasi menampilkan pesan error bahwa judul tidak boleh kosong.
  - Deadline kosong atau formatnya salah: aplikasi menampilkan pesan error bahwa deadline tidak valid.

## UC2: List Tasks
- **Aktor:** User
- **Requirement:** R3, R7
- **Langkah utama:**
  1. User meminta daftar tugas.
  2. Aplikasi membaca data tugas yang tersimpan.
  3. Aplikasi menampilkan setiap tugas beserta nomor, judul, deadline, dan status selesai.
- **Input salah:**
  - Belum ada tugas: aplikasi menampilkan pesan bahwa daftar tugas masih kosong.

## UC3: Mark Task as Done
- **Aktor:** User
- **Requirement:** R4, R7, R10
- **Langkah utama:**
  1. User memilih tugas berdasarkan nomor atau ID.
  2. Aplikasi mencari tugas tersebut.
  3. Aplikasi mengubah status tugas menjadi selesai dan menyimpannya ke file JSON.
  4. Aplikasi menampilkan pesan bahwa tugas telah ditandai selesai.
- **Input salah:**
  - Nomor atau ID tidak ditemukan: aplikasi menampilkan pesan bahwa tugas tidak ditemukan.
  - Nomor atau ID bukan angka: aplikasi meminta User memasukkan angka.

## UC4: Delete Task
- **Aktor:** User
- **Requirement:** R5, R7, R10
- **Langkah utama:**
  1. User memilih tugas berdasarkan nomor atau ID.
  2. Aplikasi mencari tugas tersebut.
  3. Aplikasi menghapus tugas dan menyimpan perubahan ke file JSON.
  4. Aplikasi menampilkan pesan bahwa tugas telah dihapus.
- **Input salah:**
  - Nomor atau ID tidak ditemukan: aplikasi menampilkan pesan bahwa tugas tidak ditemukan.
  - Nomor atau ID bukan angka: aplikasi meminta User memasukkan angka.

## UC5: Search Task
- **Aktor:** User
- **Requirement:** R6, R7
- **Langkah utama:**
  1. User memasukkan kata atau frasa yang ingin dicari.
  2. Aplikasi mencari tugas yang judulnya mengandung kata atau frasa tersebut.
  3. Aplikasi menampilkan tugas yang cocok beserta deadline dan statusnya.
- **Input salah:**
  - Tidak ada tugas yang cocok: aplikasi menampilkan pesan bahwa tugas tidak ditemukan.