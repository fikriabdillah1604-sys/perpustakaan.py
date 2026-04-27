import tkinter as tk
from tkinter import messagebox
import mysql.connector

# Koneksi ke database
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",  # sesuaikan
    database="perpustakaan"
)

cursor = db.cursor()

# Fungsi CRUD
def tambah_data():
    judul = entry_judul.get()
    penulis = entry_penulis.get()
    tahun = entry_tahun.get()

    sql = "INSERT INTO buku (judul, penulis, tahun) VALUES (%s, %s, %s)"
    val = (judul, penulis, tahun)
    cursor.execute(sql, val)
    db.commit()

    messagebox.showinfo("Sukses", "Data berhasil ditambahkan")
    tampil_data()

def tampil_data():
    listbox.delete(0, tk.END)
    cursor.execute("SELECT * FROM buku")
    for row in cursor.fetchall():
        listbox.insert(tk.END, row)

def hapus_data():
    selected = listbox.get(tk.ACTIVE)
    if selected:
        cursor.execute("DELETE FROM buku WHERE id=%s", (selected[0],))
        db.commit()
        tampil_data()

def pilih_data(event):
    selected = listbox.get(listbox.curselection())
    entry_judul.delete(0, tk.END)
    entry_penulis.delete(0, tk.END)
    entry_tahun.delete(0, tk.END)

    entry_judul.insert(0, selected[1])
    entry_penulis.insert(0, selected[2])
    entry_tahun.insert(0, selected[3])

def update_data():
    selected = listbox.get(listbox.curselection())
    sql = "UPDATE buku SET judul=%s, penulis=%s, tahun=%s WHERE id=%s"
    val = (
        entry_judul.get(),
        entry_penulis.get(),
        entry_tahun.get(),
        selected[0]
    )
    cursor.execute(sql, val)
    db.commit()
    tampil_data()

# GUI
root = tk.Tk()
root.title("CRUD Buku")

tk.Label(root, text="Judul").grid(row=0, column=0)
tk.Label(root, text="Penulis").grid(row=1, column=0)
tk.Label(root, text="Tahun").grid(row=2, column=0)

entry_judul = tk.Entry(root)
entry_penulis = tk.Entry(root)
entry_tahun = tk.Entry(root)

entry_judul.grid(row=0, column=1)
entry_penulis.grid(row=1, column=1)
entry_tahun.grid(row=2, column=1)

tk.Button(root, text="Tambah", command=tambah_data).grid(row=3, column=0)
tk.Button(root, text="Update", command=update_data).grid(row=3, column=1)
tk.Button(root, text="Hapus", command=hapus_data).grid(row=4, column=0)

listbox = tk.Listbox(root, width=50)
listbox.grid(row=5, column=0, columnspan=2)
listbox.bind("<<ListboxSelect>>", pilih_data)

tampil_data()

root.mainloop()
