
import json
from datetime import date
from pathlib import Path


# ==========================================
# BAGIAN 1: PENGELOLAAN DATA DAN TASK
# Dikerjakan oleh: Earlang Rangga Purwanto
# ==========================================

# Lokasi file penyimpanan data tugas
DATA_FILE = Path(__file__).with_name("tasks.json")


def load_tasks():
    """Membaca seluruh data tugas dari file JSON."""
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            tasks = json.load(file)

        if not isinstance(tasks, list):
            raise ValueError("Format data tugas tidak valid.")

        return tasks

    except json.JSONDecodeError:
        raise ValueError("File tasks.json rusak atau format JSON tidak valid.")


def save_tasks(tasks):
    """Menyimpan seluruh data tugas ke file JSON."""
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4, ensure_ascii=False)


def validate_title(title):
    """Memastikan judul tugas tidak kosong."""
    if not title or not title.strip():
        raise ValueError("Judul tugas tidak boleh kosong.")

    return title.strip()


def validate_deadline(deadline):
    """Memastikan deadline menggunakan format YYYY-MM-DD."""
    try:
        parsed_date = date.fromisoformat(deadline)

        if parsed_date.isoformat() != deadline:
            raise ValueError

    except (ValueError, TypeError):
        raise ValueError(
            "Deadline tidak valid. Gunakan format YYYY-MM-DD."
        )

    return deadline


def generate_task_id(tasks):
    """Membuat ID tugas unik dengan format T001, T002, dan seterusnya."""
    existing_ids = {task["id"] for task in tasks}
    number = 1

    while True:
        task_id = f"T{number:03d}"

        if task_id not in existing_ids:
            return task_id

        number += 1


def add_task(title, deadline):
    """Menambahkan tugas baru."""
    title = validate_title(title)
    deadline = validate_deadline(deadline)

    tasks = load_tasks()

    new_task = {
        "id": generate_task_id(tasks),
        "title": title,
        "deadline": deadline,
        "done": False
    }

    tasks.append(new_task)
    save_tasks(tasks)

    return new_task


def list_tasks():
    """Mengambil seluruh daftar tugas."""
    return load_tasks()


def find_task(identifier, tasks=None):
    """Mencari tugas berdasarkan nomor urutan atau ID."""
    if tasks is None:
        tasks = load_tasks()

    identifier = str(identifier).strip()

    # Pencarian berdasarkan nomor urutan
    if identifier.isdigit():
        number = int(identifier)

        if 1 <= number <= len(tasks):
            return tasks[number - 1]

        return None

    # Pencarian berdasarkan ID unik
    for task in tasks:
        if task["id"].upper() == identifier.upper():
            return task

    return None


def mark_done(identifier):
    """Menandai tugas sebagai selesai."""
    tasks = load_tasks()
    task = find_task(identifier, tasks)

    if task is None:
        return None

    task["done"] = True
    save_tasks(tasks)

    return task


def delete_task(identifier):
    """Menghapus tugas berdasarkan nomor atau ID."""
    tasks = load_tasks()
    task = find_task(identifier, tasks)

    if task is None:
        return None

    tasks.remove(task)
    save_tasks(tasks)

    return task


def search_tasks(keyword):
    """Mencari tugas berdasarkan kata atau frasa pada judul."""
    if not keyword or not keyword.strip():
        raise ValueError("Kata pencarian tidak boleh kosong.")

    keyword = keyword.strip().casefold()
    tasks = load_tasks()

    return [
        task for task in tasks
        if keyword in task["title"].casefold()
    ]


# ==========================================
# BAGIAN 2: ANTARMUKA CLI
# Dikerjakan oleh: Ferdyan Dimas Satria
#
# Ferdy melanjutkan kode di bawah bagian ini.
# ==========================================
