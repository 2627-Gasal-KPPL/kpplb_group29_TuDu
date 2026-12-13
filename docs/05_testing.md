# 05. Testing

## 5.1 Testing Overview

Pengujian dilakukan untuk memastikan seluruh fitur aplikasi TuDu berjalan sesuai dengan kebutuhan yang telah ditentukan, mencakup Functional Testing, Negative Testing, dan Edge Case Testing.

## 5.2 Functional Testing

| Test ID | Requirement ID | Test Case | Input | Expected Result | Actual Result | Status | Screenshot |
|---|---|---|---|---|---|---|---|
| FT-01 | R1 | Add Task | `add 2026-12-25 Dokumentasi Testing TuDu` | Tugas berhasil ditambahkan dengan ID TXXX. | Tugas berhasil ditambahkan dengan ID T003. | PASS | ![add-task](testing/FT-01-add-task.png) |
| FT-02 | R2 | Validate Deadline | `add 2026-12-26 Pengujian Deadline Valid` | Tugas berhasil ditambahkan dengan ID TXXX. | Tugas berhasil ditambahkan dengan ID T004. | PASS | ![validate-deadline](testing/FT-02-valid-deadline.png) |
| FT-03 | R3 | List Tasks | `list` | Daftar tugas ditampilkan. | Daftar seluruh tugas tampil sebagai list. | PASS | ![list-task](testing/FT-03-list-tasks.png) |
| FT-04 | R4 | Mark Done | `done T003` | Tugas 'XXX' berhasil diselesaikan. Status tugas berubah menjadi selesai. | Tugas 'Dokumentasi Testing TuDu' berhasil diselesaikan. | PASS | ![mark-done](testing/FT-04-mark-done.png) |
| FT-05 | R5 | Delete Task | `delete T004` | Tugas 'XXX' berhasil dihapus. | Tugas 'Pengujian Deadline Valid' berhasil dihapus. | PASS | ![delete-task](testing/FT-05-delete-task.png) |
| FT-06 | R6 | Search Task | `search Matematika` | Tugas yang sesuai kata kunci ditampilkan. | Tugas dengan kata kunci `Matematika` berhasil ditampilkan. | PASS | ![search-task](testing/FT-06-search-task.png) |
| FT-07 | R7 | JSON Persistence | Menghentikan aplikasi CLI dengan `exit` dan menjalankan ulang dengan `python src/main.py` | Data tetap tersimpan setelah aplikasi dijalankan ulang. | Data sebelum aplikasi dihentikan tetap muncul setelah dijalankan ulang. | PASS | ![json-data](testing/FT-07-json-persistence.png) |

## 5.3 Negative Testing

| Test ID | Requirement ID | Test Case | Input | Expected Result | Actual Result | Status | Screenshot |
|---|---|---|---|---|---|---|---|
| NT-01 | R8 | Empty Task Title | `add 2026-12-30` | Sistem menolak tugas dengan judul kosong dan menampilkan pesan error. | Error: Judul tugas tidak boleh kosong. | PASS | ![missing-title](testing/NT-01-missing-argument-add.png) |
| NT-02 | R9 | Missing Deadline | `add` | Sistem menolak input tanpa deadline dan menampilkan pesan error. | Error: Deadline tidak valid. Gunakan format YYYY-MM-DD. | PASS | - |
| NT-03 | R9 | Invalid Deadline | `add 30-12-2026 Tugas Testing` | Sistem menolak deadline yang tidak valid dengan pesan: Error: Deadline tidak valid. Gunakan format YYYY-MM-DD. | Error: Deadline tidak valid. Gunakan format YYYY-MM-DD. | PASS | ![invalid-deadline](testing/NT-02-invalid-deadline.png) |
| NT-04 | R10 | Missing Argument on Done and Delete | `done` `delete` | Error: Nomor atau ID tugas tidak boleh kosong. | Error: Nomor atau ID tugas tidak boleh kosong. | PASS | ![missing-argument](testing/NT-03-missing-argument-done-delete.png) |
| NT-05 | R10 | Invalid Task ID on Done and Delete | `done T999` `delete T999` | Tugas tidak ditemukan. | Tugas tidak ditemukan. | PASS | ![invalid-delete](testing/NT-04-invalid-argument-done-delete.png) |

## 5.4 Edge Case Testing

| Test ID | Requirement ID | Test Case | Input | Expected Result | Actual Result | Status | Screenshot |
|---|---|---|---|---|---|---|---|
| ET-01 | R6 | Search with No Result | `search KPPL` | Sistem memberikan informasi ketika tugas tidak ditemukan dengan pesan: Tidak ada tugas. | Tidak ada tugas. | PASS | ![search-result](testing/ET-01-search-no-result.png) |