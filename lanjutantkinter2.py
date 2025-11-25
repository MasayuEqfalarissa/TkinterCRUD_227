import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# fungsi untuk menentukan prediksi fakultas
def prediksi_fakultas(nama_siswa, biologi, fisika, inggris):
    if biologi > fisika and biologi > inggris:
        return 'Kedokteran'
    elif fisika > biologi and fisika > inggris:
        return 'Teknik'
    elif inggris > biologi and inggris > fisika:
        return 'Bahasa'
    else:
        return 'Belum dapat diprediksi!'

# implementasi untuk membuat tabel dalam database SQLite
conn = sqlite3.connect('jabuk.db')
cursor = conn.cursor()
cursor.execute('''
    CREATE TABLE IF NOT EXISTS nilai_siswa (
        id INTEGER PRIMARY KEY,
        nama_siswa TEXT,
        biologi INTEGER,
        fisika INTEGER,
        inggris INTEGER,
        prediksi_fakultas TEXT
    )
''')
conn.commit()

# membuat jendela tkinter
root = tk.Tk()
root.title('Input Nilai Siswa')


root.configure(bg="#ffd6e8")  # background 

label_style = {
    "bg": "#ffd6e8",    
    "fg": "#b30086"     
}

entry_bg = "#ffe6f2"  


# input form
label_nama = tk.Label(root, text='Nama Siswa:', **label_style)
label_nama.grid(row=0, column=0, padx=5, pady=5)
entry_nama = tk.Entry(root, bg=entry_bg)
entry_nama.grid(row=0, column=1, padx=5, pady=5)

label_bio = tk.Label(root, text='Nilai Biologi:', **label_style)
label_bio.grid(row=1, column=0, padx=5, pady=5)
entry_bio = tk.Entry(root, bg=entry_bg)
entry_bio.grid(row=1, column=1, padx=5, pady=5)

label_fis = tk.Label(root, text='Nilai Fisika:', **label_style)
label_fis.grid(row=2, column=0, padx=5, pady=5)
entry_fis = tk.Entry(root, bg=entry_bg)
entry_fis.grid(row=2, column=1, padx=5, pady=5)

label_ing = tk.Label(root, text='Nilai Inggris:', **label_style)
label_ing.grid(row=3, column=0, padx=5, pady=5)
entry_ing = tk.Entry(root, bg=entry_bg)
entry_ing.grid(row=3, column=1, padx=5, pady=5)



style = ttk.Style()
style.theme_use("default")

style.configure("Treeview",
    background="#ffb6d9",        
    fieldbackground="#ffb6d9",
    foreground="black")

style.map("Treeview",
    background=[("selected", "#ff69b4")],  
    foreground=[("selected", "white")]
)

# fungsi simpan data
def simpan_data():
    nama = entry_nama.get()
    bio = int(entry_bio.get())
    fis = int(entry_fis.get())
    ing = int(entry_ing.get())

    hasil = prediksi_fakultas(nama, bio, fis, ing)

    conn = sqlite3.connect('jabuk.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO nilai_siswa (nama_siswa, biologi, fisika, inggris, prediksi_fakultas) VALUES (?, ?, ?, ?, ?)",
                   (nama, bio, fis, ing, hasil))
    conn.commit()
    conn.close()

    messagebox.showinfo("Info", "Data berhasil disimpan")
    prediksi_fakultas ()

# fungsi update data
def update_data():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Warning", "Pilih data dulu!")
        return
    
    item = tree.item(selected)
    id_data = item['values'][0]

    nama = entry_nama.get()
    bio = int(entry_bio.get())
    fis = int(entry_fis.get())
    ing = int(entry_ing.get())

    hasil = prediksi_fakultas(nama, bio, fis, ing)

    conn = sqlite3.connect('jabuk.db')
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE nilai_siswa 
        SET nama_siswa=?, biologi=?, fisika=?, inggris=?, prediksi_fakultas=?
        WHERE id=?
    """, (nama, bio, fis, ing, hasil, id_data))
    conn.commit()
    conn.close()

    prediksi_fakultas ()
    messagebox.showinfo("Update", "Data berhasil diupdate")

# fungsi delete data
def delete_data():
    selected = tree.selection()
    if not selected:
        messagebox.showwarning("Warning", "Pilih data dulu!")
        return

    item = tree.item(selected)
    id_data = item['values'][0]

    conn = sqlite3.connect('jabuk.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM nilai_siswa WHERE id=?", (id_data,))
    conn.commit()
    conn.close()

    prediksi_fakultas()
    messagebox.showinfo("Hapus", "Data berhasil dihapus")

# TREEVIEW
columns = ("id", "nama", "bio", "fis", "ing", "prediksi")
tree = ttk.Treeview(root, columns=columns, show='headings')

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=100)

tree.grid(row=6, column=0, columnspan=3, pady=10)

# fungsi untuk menampilkan data
def prediksi_fakultas():
    for item in tree.get_children():
        tree.delete(item)

    conn = sqlite3.connect('jabuk.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM nilai_siswa")
    rows = cursor.fetchall()
    conn.close()

    for row in rows:
        tree.insert("", tk.END, values=row)

# tombol-tombol
btn_simpan = tk.Button(root, text="Submit", command=simpan_data, bg="#ff9fcc")
btn_simpan.grid(row=4, column=0, pady=10)

btn_update = tk.Button(root, text="Update", command=update_data, bg="#ff9fcc")
btn_update.grid(row=4, column=1, pady=10)

btn_delete = tk.Button(root, text="Delete", command=delete_data, bg="#ff9fcc")
btn_delete.grid(row=4, column=2, pady=10)

if __name__ == "__main__":
    prediksi_fakultas()
root.mainloop()