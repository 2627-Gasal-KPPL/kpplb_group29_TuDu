# Design: TuDu

## 1. Commands

| Command | What it does | Example |
|---|---|---|
| `add <deadline YYYY-MM-DD> <judul>` | Menambahkan tugas | `add 2026-12-20 Buy milk` |
| `list` | Melihat semua tugas | `list` |
| `done <nomor/ID>` | Menandai tugas selesai | `done 2` |
| `delete <nomor/ID>` | Menghapus tugas | `delete 1` |
| `search <kata kunci>` | Mencari tugas | `search buy milk` |
| `help` | Menampilkan daftar perintah | `help` |
| `exit` | Keluar dari aplikasi | `exit` |

Deadline ditulis dengan format `YYYY-MM-DD`, lalu setelahnya adalah judul tugas. Nomor tugas adalah urutan tugas pada `list`, dimulai dari 1. Setiap tugas juga memiliki ID unik (contoh: `T001`) untuk menandai atau menghapus tugas.

## 2. Data Storage

Data tugas disimpan dalam file `tasks.json` menggunakan format JSON. File dibaca setiap kali perintah dijalankan dan diperbarui setiap kali ada perubahan data. Jika file belum tersedia, aplikasi dimulai dengan daftar tugas kosong. Jika file rusak atau formatnya tidak valid, aplikasi menampilkan pesan error.

Setiap tugas memiliki ID, judul, deadline, dan status penyelesaian.

Contoh struktur data:

```json
[
  {
    "id": "T001",
    "title": "Buy milk",
    "deadline": "2026-12-20",
    "done": false
  }
]
```

## 3. Code Structure

| Function | Job | Req |
|---|---|---|
| `main()` | Menjalankan aplikasi dan menerima perintah dari pengguna | - |
| `add_task()` | Menambahkan tugas baru | R1, R2, R7, R8, R9 |
| `generate_task_id()` | Membuat ID tugas unik dengan format T001, T002, dan seterusnya | R1, R7 |
| `validate_title()` | Memeriksa apakah judul tugas tidak kosong | R8 |
| `validate_deadline()` | Memeriksa deadline dengan format `YYYY-MM-DD` | R2, R9 |
| `list_tasks()` | Mengambil seluruh daftar tugas | R3 |
| `show_tasks()` | Menampilkan daftar tugas beserta deadline dan status penyelesaian | R3 |
| `find_task()` | Mencari tugas berdasarkan nomor atau ID | R4, R5, R10 |
| `mark_done()` | Mengubah status tugas menjadi selesai | R4, R7, R10 |
| `delete_task()` | Menghapus tugas | R5, R7, R10 |
| `search_tasks()` | Mencari tugas berdasarkan kata pada judul | R6 |
| `show_help()` | Menampilkan daftar perintah | - |
| `load_tasks()` | Membaca data dari `tasks.json` | R7 |
| `save_tasks()` | Menyimpan data ke `tasks.json` | R7 |