import sqlite3
import tkinter as tk
from tkinter import messagebox

def create_db():
    conn = sqlite3.connect("Perpustakaan.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS nilai_siswa (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama_mahasiswa TEXT NOT NULL,
            judul_buku TEXT,
            durasi_peminjaman INTEGER,
            jumlah_buku INTEGER,
            tingkat_keterlambatan INTEGER,
            status_keanggotaan TEXT,
            nilai_prediksi INTEGER,
            hasil_prediksi TEXT,
            tanggal_peminjaman TEXT
);
    """)
    conn.commit()
    conn.close()

create_db()

def prediksi_Keterlambatan(jumlah_buku, durasi_peminjaman, tingkat_keterlambatan):
    if tingkat_keterlambatan >= 8 :
        return "Prioritas rendah"  "#ff0000"
    elif tingkat_keterlambatan >= 5 and tingkat_keterlambatan == 7 :
        if jumlah_buku >= 5 :
            return "Prioritas rendah" "#ff0000" 
        else :
            return "Prioritas sedang" "#ffee00"
    elif tingkat_keterlambatan >= 1 and tingkat_keterlambatan <= 4 :
        if jumlah_buku >= 5 :
            return "Prioritas sedang" "#fbff00" 
        else :
            return "Prioritas Tinggi" "#7bff00"
    else:
        return "Tidak Dapat Ditentukan"

def submit_nilai():
    nama = entry_nama.get().strip()
    try:
        jumlah = int(entry_jumlah.get())
        terlambat = int(entry_terlambat.get())
    except ValueError:
        messagebox.showerror("Error", "Nilai harus berupa angka!")
        return

    if not nama:
        messagebox.showerror("Error", "Nama mahasiswa tidak boleh kosong!")
        return

    hasil_prediksi = prediksi_Keterlambatan(jumlah, terlambat)

    conn = sqlite3.connect("nilai_siswa.db")
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO nilai_siswa (nama_siswa, judul_buku, durasi_peminjaman, tterlambatkat_keterlambatan, tterlambatkat_keterlambatan)
        VALUES (?, ?, ?, ?, ?)
    """, (nama, jumlah, terlambat, hasil_prediksi))
    conn.commit()
    conn.close()

    messagebox.showinfo("Hasil Prediksi", f"Prediksi Fakultas: {hasil_prediksi}")

    entry_nama.delete(0, tk.END)
    entry_jumlah.delete(0, tk.END)
    entry_terlambat.delete(0, tk.END)


root = tk.Tk()
root.title("Aplikasi Perpustakaan")
root.geometry("400x350")

label_judul = tk.Label(
    root,
    text="Aplikasi Perpustakaan",
    font=("Arial", 18, "bold"),
)
label_judul.pack(pady=10)

def buat_input(teks):
    frame = tk.Frame(root)
    frame.pack(pady=3)
    tk.Label(frame, text=teks, width=20, anchor="w").pack(side="left")
    entry = tk.Entry(frame, width=15)
    entry.pack(side="left")
    return entry

entry_nama = buat_input("Nama Mahasiswa")
entry_jumlah  = buat_input("judul_buku")
entry_terlambat= buat_input("tingkat_keterlambatan")


def on_enter(e):
    btn_submit["bg"] = "#50fa7b"
    btn_submit["fg"] = "black"

def on_leave(e):
    btn_submit["bg"] = "SystemButtonFace"
    btn_submit["fg"] = "black"

btn_submit = tk.Button(root, text="Submit Nilai", command=submit_nilai)
btn_submit.pack(pady=10)
btn_submit.bind("<Enter>", on_enter)
btn_submit.bind("<Leave>", on_leave)

root.mainloop()