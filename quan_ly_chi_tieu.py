import tkinter as tk
from tkinter import messagebox
import csv
import os

# Tao cua so
win = tk.Tk()
win.title("QUAN LY CHI TIEU CA NHAN")
win.geometry("650x550")
win.configure(bg="#eef3f8")

# Danh sach giao dich
ds = []
ten_file = "chi_tieu.csv"


# Doc du lieu tu file
def doc_file():
    if os.path.exists(ten_file):
        with open(ten_file, "r", newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            for dong in reader:
                if len(dong) == 4:
                    ds.append(dong)


# Luu du lieu vao file
def luu_file():
    with open(ten_file, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(ds)


# Cap nhat danh sach va thong ke
def cap_nhat():
    danh_sach.delete(0, tk.END)

    tong_thu = 0
    tong_chi = 0

    for gd in ds:
        loai, danh_muc, so_tien, ghi_chu = gd
        danh_sach.insert(
            tk.END, loai + " | " + danh_muc + " | "
            + format(int(so_tien), ",") + " VND | " + ghi_chu
        )

        if loai == "Thu":
            tong_thu += int(so_tien)
        else:
            tong_chi += int(so_tien)

    nhan_thu.config(text="Tong thu: " + format(tong_thu, ",") + " VND")
    nhan_chi.config(text="Tong chi: " + format(tong_chi, ",") + " VND")
    nhan_du.config(text="So du: " + format(tong_thu - tong_chi, ",") + " VND")


# Them giao dich
def them():
    loai = loai_var.get()
    danh_muc = o_danh_muc.get().strip()
    so_tien = o_so_tien.get().strip()
    ghi_chu = o_ghi_chu.get().strip()

    if danh_muc == "" or so_tien == "":
        messagebox.showwarning("Thong bao", "Hay nhap day du thong tin!")
        return

    if not so_tien.isdigit() or int(so_tien) <= 0:
        messagebox.showerror("Loi", "So tien phai la so nguyen duong!")
        return

    ds.append([loai, danh_muc, so_tien, ghi_chu])
    luu_file()
    cap_nhat()

    o_danh_muc.delete(0, tk.END)
    o_so_tien.delete(0, tk.END)
    o_ghi_chu.delete(0, tk.END)


# Xoa giao dich dang chon
def xoa():
    chon = danh_sach.curselection()

    if chon == ():
        messagebox.showwarning("Thong bao", "Hay chon giao dich can xoa!")
        return

    ds.pop(chon[0])
    luu_file()
    cap_nhat()


# Tieu de
tk.Label(
    win, text="QUAN LY CHI TIEU CA NHAN",
    font=("Arial", 18, "bold"), bg="#176b5b", fg="white",
    pady=15
).pack(fill="x")

# Khung nhap thong tin
khung = tk.Frame(win, bg="#eef3f8")
khung.pack(pady=15)

tk.Label(khung, text="Loai giao dich:", bg="#eef3f8").grid(row=0, column=0, sticky="w", pady=5)
loai_var = tk.StringVar(value="Chi")
tk.OptionMenu(khung, loai_var, "Thu", "Chi").grid(row=0, column=1, sticky="ew")

tk.Label(khung, text="Danh muc:", bg="#eef3f8").grid(row=1, column=0, sticky="w", pady=5)
o_danh_muc = tk.Entry(khung, width=30)
o_danh_muc.grid(row=1, column=1, pady=5)

tk.Label(khung, text="So tien (VND):", bg="#eef3f8").grid(row=2, column=0, sticky="w", pady=5)
o_so_tien = tk.Entry(khung, width=30)
o_so_tien.grid(row=2, column=1, pady=5)

tk.Label(khung, text="Ghi chu:", bg="#eef3f8").grid(row=3, column=0, sticky="w", pady=5)
o_ghi_chu = tk.Entry(khung, width=30)
o_ghi_chu.grid(row=3, column=1, pady=5)

tk.Button(
    khung, text="Them giao dich", command=them,
    bg="#176b5b", fg="white", width=15
).grid(row=4, column=1, pady=10, sticky="e")

# Danh sach giao dich
tk.Label(win, text="DANH SACH GIAO DICH",
         font=("Arial", 12, "bold"), bg="#eef3f8").pack()

danh_sach = tk.Listbox(win, width=75, height=10)
danh_sach.pack(pady=8)

tk.Button(
    win, text="Xoa giao dich da chon", command=xoa,
    bg="#c94c4c", fg="white"
).pack(pady=5)

# Thong ke
nhan_thu = tk.Label(win, text="Tong thu: 0 VND",
                    font=("Arial", 11, "bold"), bg="#eef3f8", fg="green")
nhan_thu.pack(pady=3)

nhan_chi = tk.Label(win, text="Tong chi: 0 VND",
                    font=("Arial", 11, "bold"), bg="#eef3f8", fg="red")
nhan_chi.pack(pady=3)

nhan_du = tk.Label(win, text="So du: 0 VND",
                   font=("Arial", 11, "bold"), bg="#eef3f8", fg="blue")
nhan_du.pack(pady=3)

# Chay chuong trinh
doc_file()
cap_nhat()
win.mainloop()
