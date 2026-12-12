# Rencana Proyek: TuDu

## 1. Gambaran Umum Proyek

- **Nama Proyek:** TuDu
- **Jenis Proyek:** Command Line Interface (CLI) Application
- **Bahasa Pemrograman:** Python
- **Penyimpanan Data:** JSON
- **Metode SDLC:** Waterfall

TuDu merupakan aplikasi berbasis command line sederhana yang membantu mahasiswa mengelola tugas, termasuk deadline, melalui terminal.

## 2. Permasalahan dan Pengguna

Mahasiswa sering menerima tugas dari beberapa mata kuliah dengan deadline yang berbeda-beda. Jika tugas tersebut tidak dicatat dengan baik, mahasiswa dapat melupakan tugas penting atau melewati deadline yang telah ditentukan.

TuDu ditujukan bagi mahasiswa yang membutuhkan cara sederhana untuk mencatat, melihat, mencari, dan mengelola tugas beserta deadline melalui aplikasi terminal.

## 3. Tujuan Proyek

Tujuan dari pembuatan TuDu adalah:
- Memungkinkan pengguna menambahkan tugas dengan judul dan deadline yang wajib diisi.
- Memungkinkan pengguna melihat seluruh tugas yang tersimpan, termasuk deadline dan status penyelesaiannya.
- Memungkinkan pengguna menandai tugas sebagai selesai.
- Memungkinkan pengguna menghapus tugas.
- Memungkinkan pengguna mencari tugas berdasarkan judul.
- Menyimpan data tugas agar tetap tersedia di sesi penggunaan berikutnya menggunakan file JSON.

## 4. Metode SDLC

Proyek ini menggunakan metode **Waterfall**. Metode ini dipilih karena proyek memiliki ruang lingkup yang relatif kecil dan fitur-fitur awalnya dapat ditentukan sebelum proses implementasi dimulai.

Tim akan mengerjakan tahapan berikut secara berurutan:

1. Plan
2. Requirements
3. Use Case
4. Design
5. Code
6. Test

Hasil dari setiap tahapan akan ditinjau terlebih dahulu sebelum tim melanjutkan ke tahapan berikutnya. Jika selama implementasi atau pengujian ditemukan perubahan yang diperlukan, dokumen proyek terkait juga akan diperbarui.

## 5. Anggota Tim dan Tanggung Jawab

| Anggota | NRP | Tanggung Jawab Utama |
|---|---|---|
| Earlang Rangga Purwanto | 5025251054 | Mengoordinasikan rencana proyek; menyusun dan meninjau requirements; mengimplementasikan fitur Add Task, List Tasks, dan Search Task. |
| Ferdyan Dimas Satria | 5025251034 | Menyusun dan meninjau dokumentasi use case; membuat use case diagram; mengimplementasikan fitur Mark Task as Done, Delete Task, serta fungsi penyimpanan dan pemuatan data JSON. |

**Tanggung jawab bersama:**
- Meninjau dokumen dan kode satu sama lain.
- Mengintegrasikan seluruh fitur aplikasi.
- Menguji aplikasi secara menyeluruh, termasuk input yang tidak valid dan kondisi khusus.
- Memperbaiki bug dan menjalankan ulang pengujian yang gagal.
- Menyiapkan README dan slide presentasi.
- Memastikan kedua anggota dapat menjelaskan keseluruhan proyek.

Pembagian tanggung jawab di atas menunjukkan fokus awal masing-masing anggota. Kedua anggota tetap akan berpartisipasi dalam setiap tahapan SDLC.

## 6. Jadwal Proyek

Jadwal berikut direncanakan untuk periode pengerjaan selama 14 hari. Tim akan menyesuaikan nomor hari apabila deadline sebenarnya dari evaluator mengharuskan adanya perubahan.

| Hari | Tahapan | Kegiatan yang Direncanakan | Hasil yang Diharapkan |
|---|---|---|---|
| 1 | Plan | Menentukan ruang lingkup proyek, anggota, metode, dan jadwal | `01_plan.md` |
| 2–3 | Requirements | Mengidentifikasi dan meninjau requirements yang jelas serta dapat diuji | `02_requirements.md` |
| 4–5 | Use Case | Mengidentifikasi aktor dan use case; membuat diagram serta deskripsi | `03_use_case/` |
| 6 | Design | Menentukan perintah CLI, format data JSON, dan struktur kode | `04_design.md` |
| 7–10 | Code | Mengimplementasikan dan mengintegrasikan fitur yang telah direncanakan | Source code di `src/` |
| 11–12 | Test | Menjalankan test case, mencatat hasil aktual, memperbaiki bug, dan melakukan pengujian ulang | `05_testing.md` |
| 13 | Dokumentasi | Melengkapi petunjuk penggunaan dan meninjau file proyek | `README.md` |
| 14 | Presentasi dan Pemeriksaan Akhir | Menyiapkan slide serta memeriksa repository dan aplikasi | `slides.pdf` |

## 7. Ruang Lingkup Proyek

TuDu menyediakan fitur-fitur utama berikut:

1. **Add Task:** Menambahkan tugas dengan judul dan deadline yang wajib diisi.
2. **List Tasks:** Menampilkan seluruh tugas yang tersimpan, termasuk deadline dan status penyelesaiannya.
3. **Mark Task as Done:** Menandai tugas yang dipilih sebagai selesai.
4. **Delete Task:** Menghapus tugas yang dipilih.
5. **Search Task:** Mencari tugas menggunakan kata atau frasa yang terdapat pada judul tugas.

Data tugas akan disimpan dalam file JSON dan dimuat kembali ketika aplikasi dijalankan. Deadline wajib dimasukkan menggunakan format `YYYY-MM-DD`.

## 8. Hasil yang Diharapkan

Hasil akhir yang diharapkan adalah aplikasi CLI yang dapat dijalankan melalui terminal, menyediakan minimal empat use case, mewajibkan deadline pada setiap tugas baru, menyimpan data tugas dalam format JSON, serta memberikan informasi yang jelas ketika pengguna memasukkan input yang tidak valid.

Repository proyek juga akan berisi dokumen SDLC, source code, README, hasil pengujian, dan slide presentasi sesuai dengan ketentuan mata kuliah.