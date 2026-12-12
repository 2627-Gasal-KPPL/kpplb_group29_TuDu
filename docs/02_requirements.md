# Requirements: TuDu

## 1. Hal yang Harus Dilakukan Aplikasi

| ID | Requirement |
|---|---|
| R1 | Pengguna dapat menambahkan tugas baru dengan memasukkan judul tugas dan deadline. |
| R2 | Aplikasi mewajibkan setiap tugas memiliki deadline dengan format `YYYY-MM-DD`. |
| R3 | Pengguna dapat melihat seluruh tugas yang tersimpan, termasuk judul, deadline, dan status penyelesaian setiap tugas. |
| R4 | Pengguna dapat menandai tugas sebagai selesai dengan memilih nomor atau ID tugas. |
| R5 | Pengguna dapat menghapus tugas dengan memilih nomor atau ID tugas. |
| R6 | Pengguna dapat mencari tugas menggunakan kata atau frasa yang terdapat pada judul tugas. |
| R7 | Aplikasi menyimpan data tugas ke dalam file JSON dan memuat kembali data yang tersimpan ketika aplikasi dijalankan. |

## 2. Validasi Input

| ID | Requirement |
|---|---|
| R8 | Aplikasi menolak judul tugas yang kosong dan menampilkan pesan kesalahan yang jelas. |
| R9 | Aplikasi menolak deadline yang kosong atau tidak valid dan menampilkan pesan kesalahan yang jelas. |
| R10 | Aplikasi menolak nomor atau ID tugas yang tidak valid atau tidak ditemukan ketika pengguna menandai atau menghapus tugas, tanpa menyebabkan aplikasi berhenti secara tiba-tiba. |

## 3. Catatan dan Ruang Lingkup

- Setiap tugas memiliki judul, deadline yang wajib diisi, dan status penyelesaian.
- Format deadline adalah `YYYY-MM-DD`.
- Aplikasi berbasis command line dan tidak memerlukan antarmuka grafis.
- Data tugas disimpan secara lokal dalam format JSON.
- Requirement akan dirujuk menggunakan ID masing-masing dalam dokumentasi use case, design, dan testing.