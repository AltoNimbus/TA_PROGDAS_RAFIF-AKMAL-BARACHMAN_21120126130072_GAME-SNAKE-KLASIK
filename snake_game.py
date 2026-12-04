# ==============================================================
#  PEMBUATAN GAME SNAKE KLASIK
#  Tugas Akhir Praktikum Pemrograman Dasar 2026
#  Nama : Rafif Akmal Barachman
#  NIM  : 21120126130072
#
#  Bahasa  : Python 3
#  Library : tkinter (bawaan Python), random, os
#  Kontrol : Panah / WASD = gerak, Spasi / P = pause
#
#  Modul praktikum yang diterapkan:
#   1. Variabel, Tipe Data, dan Array -> konstanta, list, dictionary
#   2. Pengkondisian                  -> cek tabrakan, arah, level
#   3. Perulangan                     -> menggambar badan, cari posisi makanan
#   4. Function & Method              -> fungsi high score, method tiap class
#   5. OOP I                          -> class, object, constructor, inheritance
#   6. OOP II                         -> abstraction, encapsulation,
#                                        polymorphism, getter & setter
#   7. Stack & Queue                  -> badan ular (Queue), riwayat skor (Stack)
#   8. GUI Programming                -> tkinter (Canvas, Label, Button,
#                                        Combobox, messagebox)
# ==============================================================

import tkinter as tk
from tkinter import messagebox, ttk
import random
import os

# ---------------- MODUL 1: VARIABEL, TIPE DATA, ARRAY ----------------
UKURAN_KOTAK = 20                  # int  : ukuran 1 kotak (pixel)
JUMLAH_KOLOM = 34                  # int  : lebar arena (kotak)
JUMLAH_BARIS = 22                  # int  : tinggi arena (kotak)
LEBAR_ARENA = UKURAN_KOTAK * JUMLAH_KOLOM
TINGGI_ARENA = UKURAN_KOTAK * JUMLAH_BARIS
# str : file penyimpanan high score (disimpan di folder yang sama dengan program)
FILE_HIGHSCORE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "highscore.txt")

# dictionary: nama level -> jeda per langkah (milidetik)
LEVEL = {
    "Mudah": 150,
    "Sedang": 100,
    "Sulit": 65,
}

# dictionary: tombol keyboard -> arah (dx, dy) dalam bentuk tuple
ARAH_TOMBOL = {
    "Up": (0, -1), "w": (0, -1),
    "Down": (0, 1), "s": (0, 1),
    "Left": (-1, 0), "a": (-1, 0),
    "Right": (1, 0), "d": (1, 0),
}

WARNA_LATAR = "#1e1e1e"
WARNA_GRID = "#262626"
WARNA_KEPALA = "#4caf50"
WARNA_BADAN = "#2e7d32"


# ---------------- MODUL 7: STRUKTUR DATA QUEUE ----------------
class Queue:
    """Antrean FIFO. Dipakai untuk menyimpan posisi badan ular:
    kepala baru di-enqueue di belakang antrean, ekor di-dequeue dari depan."""

    def __init__(self):
        self.__data = []

    def enqueue(self, item):
        self.__data.append(item)

    def dequeue(self):
        if len(self.__data) > 0:
            return self.__data.pop(0)
        return None

    def getBelakang(self):
        # elemen paling belakang = kepala ular
        return self.__data[-1]

    def berisi(self, item):
        return item in self.__data

    def getSemua(self):
        return list(self.__data)

    def ukuran(self):
        return len(self.__data)


# ---------------- MODUL 7: STRUKTUR DATA STACK ----------------
class Stack:
    """Tumpukan LIFO. Dipakai untuk riwayat skor:
    skor permainan terakhir selalu berada di paling atas."""

    def __init__(self, kapasitas):
        self.__data = []
        self.__kapasitas = kapasitas

    def push(self, item):
        if len(self.__data) == self.__kapasitas:
            self.__data.pop(0)        # buang data paling lama jika penuh
        self.__data.append(item)

    def pop(self):
        if len(self.__data) > 0:
            return self.__data.pop()
        return None

    def peek(self):
        if len(self.__data) > 0:
            return self.__data[-1]
        return None

    def isKosong(self):
        return len(self.__data) == 0

    def getIsiDariAtas(self):
        hasil = []
        for i in range(len(self.__data) - 1, -1, -1):   # MODUL 3: perulangan
            hasil.append(self.__data[i])
        return hasil


# ---------------- MODUL 5 & 6: OOP (ABSTRACTION & INHERITANCE) ----------------
class ObjekGame:
    """Class abstrak (induk) untuk semua objek di arena.
    Hanya menyimpan hal penting: posisi dan warna."""

    def __init__(self, posisi, warna):
        self._posisi = posisi        # protected: boleh dipakai class turunan
        self._warna = warna

    # getter & setter
    def getPosisi(self):
        return self._posisi

    def setPosisi(self, posisiBaru):
        self._posisi = posisiBaru

    def getWarna(self):
        return self._warna

    def gambar(self, canvas):
        # method abstrak: wajib di-override oleh class turunan
        raise NotImplementedError("Method gambar() harus dibuat di class turunan")


class Makanan(ObjekGame):
    """Class induk makanan. Turunan dari ObjekGame (inheritance)."""

    def __init__(self, posisi, warna, poin):
        super().__init__(posisi, warna)
        self.__poin = poin           # private (encapsulation)

    def getPoin(self):
        return self.__poin

    def isKedaluwarsa(self):
        return False                 # makanan biasa tidak pernah hilang

    def kurangiUmur(self):
        pass

    def gambar(self, canvas):
        x = self._posisi[0] * UKURAN_KOTAK
        y = self._posisi[1] * UKURAN_KOTAK
        canvas.create_oval(x + 2, y + 2, x + UKURAN_KOTAK - 2,
                           y + UKURAN_KOTAK - 2, fill=self._warna, outline="")


class MakananBiasa(Makanan):
    """Apel merah, +10 poin, menambah panjang 1 kotak."""

    def __init__(self, posisi):
        super().__init__(posisi, "#e53935", 10)


class MakananBonus(Makanan):
    """Bintang emas, +30 poin, hanya muncul sebentar lalu hilang."""

    def __init__(self, posisi, umur):
        super().__init__(posisi, "#ffd54f", 30)
        self.__umur = umur           # sisa langkah sebelum hilang

    # POLYMORPHISM: method dengan nama sama, isi berbeda dari class induk
    def isKedaluwarsa(self):
        return self.__umur <= 0

    def kurangiUmur(self):
        self.__umur -= 1

    def gambar(self, canvas):
        x = self._posisi[0] * UKURAN_KOTAK
        y = self._posisi[1] * UKURAN_KOTAK
        s = UKURAN_KOTAK
        titik = [x + s * 0.5, y + 1, x + s * 0.62, y + s * 0.38, x + s - 1, y + s * 0.38,
                 x + s * 0.69, y + s * 0.6, x + s * 0.8, y + s - 1, x + s * 0.5, y + s * 0.75,
                 x + s * 0.2, y + s - 1, x + s * 0.31, y + s * 0.6, x + 1, y + s * 0.38,
                 x + s * 0.38, y + s * 0.38]
        canvas.create_polygon(titik, fill=self._warna, outline="")


class Ular(ObjekGame):
    """Ular pemain. Badannya disimpan dalam Queue."""

    def __init__(self, posisiAwal, panjangAwal):
        super().__init__(posisiAwal, WARNA_KEPALA)
        self.__badan = Queue()
        self.__arah = (1, 0)                # awalnya bergerak ke kanan
        self.__arahBerikutnya = (1, 0)
        self.__tumbuh = 0                   # sisa kotak yang harus ditambah
        # isi badan dari ekor ke kepala
        for i in range(panjangAwal - 1, -1, -1):
            self.__badan.enqueue((posisiAwal[0] - i, posisiAwal[1]))

    def getKepala(self):
        return self.__badan.getBelakang()

    def getPanjang(self):
        return self.__badan.ukuran()

    def setArah(self, arahBaru):
        # MODUL 2: ular tidak boleh berbalik arah 180 derajat
        if arahBaru[0] == -self.__arah[0] and arahBaru[1] == -self.__arah[1]:
            return
        self.__arahBerikutnya = arahBaru

    def tumbuh(self, jumlah):
        self.__tumbuh += jumlah

    def posisiBerikutnya(self):
        kepala = self.getKepala()
        return (kepala[0] + self.__arahBerikutnya[0],
                kepala[1] + self.__arahBerikutnya[1])

    def bergerak(self):
        self.__arah = self.__arahBerikutnya
        kepalaBaru = self.posisiBerikutnya()
        self.__badan.enqueue(kepalaBaru)     # kepala baru masuk antrean
        self._posisi = kepalaBaru
        if self.__tumbuh > 0:
            self.__tumbuh -= 1               # ekor tidak dibuang -> ular memanjang
        else:
            self.__badan.dequeue()           # ekor keluar antrean

    def menabrakDiriSendiri(self, posisi):
        semua = self.__badan.getSemua()
        # ekor (indeks 0) akan bergeser, jadi tidak dihitung, kecuali ular sedang tumbuh
        if self.__tumbuh == 0:
            semua = semua[1:]
        return posisi in semua

    def menempati(self, posisi):
        return self.__badan.berisi(posisi)

    def gambar(self, canvas):
        semua = self.__badan.getSemua()
        for i in range(len(semua)):          # MODUL 3: perulangan
            x = semua[i][0] * UKURAN_KOTAK
            y = semua[i][1] * UKURAN_KOTAK
            if i == len(semua) - 1:
                warna = WARNA_KEPALA
            else:
                warna = WARNA_BADAN
            canvas.create_rectangle(x + 1, y + 1, x + UKURAN_KOTAK - 1,
                                    y + UKURAN_KOTAK - 1, fill=warna, outline="")


# ---------------- MODUL 4: FUNCTION (HIGH SCORE) ----------------
def bacaHighScore():
    """Membaca high score dari file. Jika belum ada, kembalikan 0."""
    if not os.path.exists(FILE_HIGHSCORE):
        return 0
    try:
        with open(FILE_HIGHSCORE, "r") as f:
            return int(f.read().strip())
    except ValueError:
        return 0


def simpanHighScore(skor):
    with open(FILE_HIGHSCORE, "w") as f:
        f.write(str(skor))


def posisiAcakKosong(ular, makananLain):
    """Mencari posisi acak yang tidak ditempati ular / makanan lain."""
    while True:                              # MODUL 3: perulangan while
        posisi = (random.randint(0, JUMLAH_KOLOM - 1),
                  random.randint(0, JUMLAH_BARIS - 1))
        terpakai = False
        for m in makananLain:
            if m is not None and m.getPosisi() == posisi:
                terpakai = True
        if not ular.menempati(posisi) and not terpakai:
            return posisi


# ---------------- MODUL 8: GUI PROGRAMMING (TKINTER) ----------------
class AplikasiSnake:
    """Class utama aplikasi: mengatur tampilan dan jalannya permainan."""

    def __init__(self, root):
        self.__root = root
        root.title("Snake Klasik - Rafif Akmal Barachman")
        root.resizable(False, False)
        root.configure(bg=WARNA_LATAR)

        self.__highScore = bacaHighScore()
        self.__riwayat = Stack(5)            # menyimpan 5 skor terakhir
        self.__sedangMain = False
        self.__pause = False
        self.__idTimer = None

        self.__buatTampilan()
        root.bind("<Key>", self.__tekanTombol)
        self.__tampilkanMenu()

    # ---------- membuat komponen GUI ----------
    def __buatTampilan(self):
        panel = tk.Frame(self.__root, bg="#333333")
        panel.pack(fill="x")

        self.__labelSkor = tk.Label(panel, text="Skor: 0", fg="white", bg="#333333",
                                    font=("Arial", 13, "bold"))
        self.__labelSkor.pack(side="left", padx=10, pady=6)

        self.__labelHigh = tk.Label(panel, text="High Score: " + str(self.__highScore),
                                    fg="#ffd54f", bg="#333333", font=("Arial", 13, "bold"))
        self.__labelHigh.pack(side="right", padx=10)

        self.__labelLevel = tk.Label(panel, text="", fg="#bbbbbb", bg="#333333",
                                     font=("Arial", 11))
        self.__labelLevel.pack(side="right", padx=10)

        self.__canvas = tk.Canvas(self.__root, width=LEBAR_ARENA, height=TINGGI_ARENA,
                                  bg=WARNA_LATAR, highlightthickness=2,
                                  highlightbackground="#555555")
        self.__canvas.pack()

        bawah = tk.Frame(self.__root, bg=WARNA_LATAR)
        bawah.pack(fill="x", pady=8)

        tk.Label(bawah, text="Level:", fg="white", bg=WARNA_LATAR,
                 font=("Arial", 11)).pack(side="left", padx=(10, 4))
        self.__comboLevel = ttk.Combobox(bawah, values=list(LEVEL), state="readonly",
                                         width=8)
        self.__comboLevel.current(0)
        self.__comboLevel.pack(side="left")

        self.__tombolMulai = tk.Button(bawah, text="Mulai", width=10, bg="#4caf50",
                                       fg="white", command=self.mulaiGame)
        self.__tombolMulai.pack(side="left", padx=10)

        self.__tombolPause = tk.Button(bawah, text="Pause", width=10,
                                       command=self.togglePause, state="disabled")
        self.__tombolPause.pack(side="left")

        tk.Button(bawah, text="Riwayat Skor", width=12,
                  command=self.tampilkanRiwayat).pack(side="left", padx=10)

        tk.Button(bawah, text="Keluar", width=8, bg="#c62828", fg="white",
                  command=self.__root.destroy).pack(side="right", padx=10)

    def __gambarGrid(self):
        for i in range(JUMLAH_KOLOM):
            x = i * UKURAN_KOTAK
            self.__canvas.create_line(x, 0, x, TINGGI_ARENA, fill=WARNA_GRID)
        for j in range(JUMLAH_BARIS):
            y = j * UKURAN_KOTAK
            self.__canvas.create_line(0, y, LEBAR_ARENA, y, fill=WARNA_GRID)

    def __tampilkanMenu(self):
        self.__canvas.delete("all")
        self.__gambarGrid()
        tengahX = LEBAR_ARENA // 2
        self.__canvas.create_text(tengahX, 140, text="SNAKE KLASIK", fill=WARNA_KEPALA,
                                  font=("Arial", 36, "bold"))
        self.__canvas.create_text(tengahX, 200, fill="white", font=("Arial", 13),
                                  text="Pilih level lalu tekan tombol Mulai (atau Enter)")
        self.__canvas.create_text(tengahX, 240, fill="#bbbbbb", font=("Arial", 11),
                                  text="Panah / WASD = gerak     Spasi / P = pause")
        self.__canvas.create_text(tengahX, 290, fill="#e53935", font=("Arial", 11),
                                  text="Apel merah = +10 poin")
        self.__canvas.create_text(tengahX, 312, fill="#ffd54f", font=("Arial", 11),
                                  text="Bintang emas = +30 poin (cepat hilang!)")

    # ---------- alur permainan ----------
    def mulaiGame(self):
        if self.__idTimer is not None:
            self.__root.after_cancel(self.__idTimer)

        self.__level = self.__comboLevel.get()
        self.__jeda = LEVEL[self.__level]
        self.__ular = Ular((JUMLAH_KOLOM // 2, JUMLAH_BARIS // 2), 3)
        self.__makanan = MakananBiasa(posisiAcakKosong(self.__ular, []))
        self.__bonus = None
        self.__skor = 0
        self.__jumlahMakan = 0
        self.__sedangMain = True
        self.__pause = False

        self.__comboLevel.configure(state="disabled")
        self.__tombolMulai.configure(text="Ulangi")
        self.__tombolPause.configure(state="normal", text="Pause")
        self.__labelLevel.configure(text="Level: " + self.__level)
        self.__perbaruiSkor()
        self.__langkah()

    def __langkah(self):
        """Satu langkah permainan, dipanggil berulang dengan root.after()."""
        if not self.__sedangMain:
            return
        if self.__pause:
            self.__idTimer = self.__root.after(self.__jeda, self.__langkah)
            return

        # 1. cek tabrakan sebelum bergerak (MODUL 2: pengkondisian)
        target = self.__ular.posisiBerikutnya()
        if (target[0] < 0 or target[0] >= JUMLAH_KOLOM or
                target[1] < 0 or target[1] >= JUMLAH_BARIS):
            self.__gameOver("Ular menabrak dinding!")
            return
        if self.__ular.menabrakDiriSendiri(target):
            self.__gameOver("Ular menabrak badannya sendiri!")
            return

        # 2. gerakkan ular
        self.__ular.bergerak()
        kepala = self.__ular.getKepala()

        # 3. cek makan
        if kepala == self.__makanan.getPosisi():
            self.__makan(self.__makanan)
            self.__makanan = MakananBiasa(posisiAcakKosong(self.__ular, [self.__bonus]))
            # setiap 5 apel, muncul bintang bonus
            if self.__jumlahMakan % 5 == 0 and self.__bonus is None:
                self.__bonus = MakananBonus(
                    posisiAcakKosong(self.__ular, [self.__makanan]), 40)

        if self.__bonus is not None:
            if kepala == self.__bonus.getPosisi():
                self.__makan(self.__bonus)
                self.__bonus = None
            else:
                self.__bonus.kurangiUmur()
                if self.__bonus.isKedaluwarsa():
                    self.__bonus = None

        # 4. gambar ulang
        self.__gambarSemua()
        self.__idTimer = self.__root.after(self.__jeda, self.__langkah)

    def __makan(self, makanan):
        # polymorphism: getPoin() berbeda untuk MakananBiasa dan MakananBonus
        self.__skor += makanan.getPoin()
        self.__ular.tumbuh(1)
        if isinstance(makanan, MakananBiasa):
            self.__jumlahMakan += 1
            # setiap 50 poin, kecepatan bertambah (jeda dikurangi)
            if self.__skor % 50 == 0 and self.__jeda > 45:
                self.__jeda -= 5
        self.__perbaruiSkor()

    def __gambarSemua(self):
        self.__canvas.delete("all")
        self.__gambarGrid()
        # polymorphism: semua objek dipanggil dengan method yang sama, gambar()
        daftarObjek = [self.__makanan, self.__bonus, self.__ular]
        for objek in daftarObjek:
            if objek is not None:
                objek.gambar(self.__canvas)

    def __perbaruiSkor(self):
        self.__labelSkor.configure(text="Skor: " + str(self.__skor))
        tertinggi = max(self.__skor, self.__highScore)
        self.__labelHigh.configure(text="High Score: " + str(tertinggi))

    def __gameOver(self, alasan):
        self.__sedangMain = False
        self.__comboLevel.configure(state="readonly")
        self.__tombolMulai.configure(text="Main Lagi")
        self.__tombolPause.configure(state="disabled")

        self.__riwayat.push(self.__level + " - " + str(self.__skor) + " poin")

        pesan = alasan + "\n\nSkor kamu: " + str(self.__skor)
        pesan += "\nPanjang ular: " + str(self.__ular.getPanjang())
        if self.__skor > self.__highScore:
            self.__highScore = self.__skor
            simpanHighScore(self.__highScore)
            pesan += "\n\nREKOR BARU!"

        tengahX = LEBAR_ARENA // 2
        self.__canvas.create_text(tengahX, TINGGI_ARENA // 2 - 20, text="GAME OVER",
                                  fill="#e53935", font=("Arial", 36, "bold"))
        self.__canvas.create_text(tengahX, TINGGI_ARENA // 2 + 25, fill="white",
                                  font=("Arial", 13),
                                  text="Tekan Main Lagi atau Enter")
        self.__perbaruiSkor()
        messagebox.showinfo("Game Over", pesan)

    def togglePause(self):
        if not self.__sedangMain:
            return
        self.__pause = not self.__pause
        if self.__pause:
            self.__tombolPause.configure(text="Lanjut")
            self.__canvas.create_text(LEBAR_ARENA // 2, TINGGI_ARENA // 2, text="PAUSE",
                                      fill="#ffd54f", font=("Arial", 36, "bold"),
                                      tags="pause")
        else:
            self.__tombolPause.configure(text="Pause")
            self.__canvas.delete("pause")

    def tampilkanRiwayat(self):
        if self.__riwayat.isKosong():
            messagebox.showinfo("Riwayat Skor", "Belum ada permainan yang selesai.")
            return
        teks = "5 permainan terakhir (terbaru di atas):\n\n"
        nomor = 1
        for data in self.__riwayat.getIsiDariAtas():
            teks += str(nomor) + ". " + data + "\n"
            nomor += 1
        messagebox.showinfo("Riwayat Skor", teks)

    def __tekanTombol(self, event):
        tombol = event.keysym
        if tombol in ("Return", "KP_Enter"):
            if not self.__sedangMain:
                self.mulaiGame()
            return
        if tombol in ("space", "p", "P"):
            self.togglePause()
            return
        if not self.__sedangMain or self.__pause:
            return
        if len(tombol) == 1:
            tombol = tombol.lower()
        if tombol in ARAH_TOMBOL:
            self.__ular.setArah(ARAH_TOMBOL[tombol])


if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiSnake(root)
    root.mainloop()
