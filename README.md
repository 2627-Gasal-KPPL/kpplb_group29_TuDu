# TuDu

**TuDu** adalah aplikasi manajemen tugas sederhana berbasis Command Line Interface (CLI) yang dibangun menggunakan Python. Aplikasi ini membantu mahasiswa mengatur dan mengelola tugas dengan mencatat judul serta tenggat waktu pengerjaannya.

## Project Overview

TuDu menyediakan cara sederhana untuk mengelola tugas secara langsung melalui terminal. Pengguna dapat menambahkan tugas, melihat daftar tugas, menandai tugas yang telah selesai, menghapus tugas, dan mencari tugas berdasarkan judul.

## Features

1. **Add Task** — Menambahkan tugas baru dengan judul dan tenggat waktu.
2. **List Tasks** — Menampilkan seluruh tugas yang tersimpan beserta tenggat waktu dan status penyelesaiannya.
3. **Mark Task as Done** — Mengubah status tugas menjadi selesai.
4. **Delete Task** — Menghapus tugas dari daftar.
5. **Search Task** — Mencari tugas berdasarkan kata atau frasa yang terdapat pada judul.

## Technology

- **Programming Language:** Python
- **Data Storage:** JSON
- **Interface:** Command Line Interface (CLI)
- **SDLC Methodology:** Waterfall

## Team Members

| Name | Student ID |
|---|---|
| Earlang Rangga Purwanto | 5025251054 |
| Ferdyan Dimas Satria | 5025251034 |

## Project Structure

```text
kpplb_group29_TuDu/
├── README.md
├── docs/
│   ├── 01_plan.md
│   ├── 02_requirements.md
│   ├── 03_use_case/
│   │   ├── .gitkeep
│   │   ├── use_case_diagram.png
│   │   └── use_cases.md
│   ├── 04_design.md
│   ├── 05_testing.md
│   ├── testing/
│   │   └── [Screenshot pengujian]
│   └── slides.pdf
└── src/
    ├── .gitkeep
    └── main.py
```

## How to Run

### Prerequisites

Pastikan Python sudah terpasang di komputer.

Periksa instalasi Python menggunakan perintah berikut:

```bash
python --version
```

### Steps

1. Clone repository:

```bash
git clone https://github.com/2627-Gasal-KPPL/kpplb_group29_TuDu.git
```

2. Masuk ke direktori project:

```bash
cd kpplb_group29_TuDu
```

3. Jalankan aplikasi:

```bash
python src/main.py
```

4. Ikuti instruksi yang ditampilkan pada terminal untuk mulai mengelola tugas.

## Project Documentation

- [Project Plan](docs/01_plan.md)
- [Requirements](docs/02_requirements.md)
- [Use Case Documentation](docs/03_use_case/use_cases.md)
- [Use Case Diagram](docs/03_use_case/use_case_diagram.png)
- [System Design](docs/04_design.md)
- [Testing](docs/05_testing.md)
- [Slides](docs/slides.pdf)