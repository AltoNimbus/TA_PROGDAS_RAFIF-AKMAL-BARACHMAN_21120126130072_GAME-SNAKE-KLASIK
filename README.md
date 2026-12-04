# Game Snake Klasik

Tugas Akhir Praktikum Pemrograman Dasar 2026

- **Nama:** Rafif Akmal Barachman
- **NIM:** 21120126130072
- **Asisten Pembimbing:** Adriel Christofer Widya

## Deskripsi

Game Snake klasik berbasis GUI yang dibuat dengan Python dan Tkinter. Pemain mengendalikan ular untuk memakan makanan, mengumpulkan skor, dan menghindari tabrakan dengan dinding maupun badan sendiri.

## Fitur

- Tiga level kesulitan: Mudah, Sedang, Sulit
- Apel merah (+10 poin) dan bintang emas bonus (+30 poin, hanya muncul sementara)
- Kecepatan ular bertambah seiring naiknya skor
- High score tersimpan otomatis ke file `highscore.txt`
- Riwayat 5 skor terakhir (memakai struktur data Stack)
- Pause / lanjut

## Cara Menjalankan

Program hanya memakai library bawaan Python, jadi tidak perlu install apa pun.

```
python snake_game.py
```

Di macOS/Linux gunakan `python3 snake_game.py`.

## Kontrol

| Tombol | Fungsi |
|---|---|
| Panah / W A S D | Menggerakkan ular |
| Spasi / P | Pause / lanjut |
| Enter | Mulai / main lagi |

## Modul Praktikum yang Diterapkan

1. Variabel, Tipe Data, dan Array: konstanta, list, dictionary, tuple
2. Pengkondisian: cek tabrakan, cek makan, larangan berbalik arah
3. Perulangan: menggambar badan dan grid, mencari posisi makanan
4. Function & Method: fungsi high score, method di setiap class
5. OOP I: class, object, constructor, inheritance
6. OOP II: abstraction, encapsulation, polymorphism, getter & setter
7. Stack & Queue: Queue untuk badan ular, Stack untuk riwayat skor
8. GUI Programming: Tkinter (Canvas, Label, Button, Combobox, messagebox)
