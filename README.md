# Belajar Python Indonesia

Latihan dasar pemrograman Python berbahasa Indonesia, dengan **penguji otomatis**
supaya bisa berlatih mandiri dan tahu jawabanmu benar tanpa harus membuka solusi.

## Asal repositori ini

Repositori ini adalah fork dari
[laymonage/TarungLabDDP1](https://github.com/laymonage/TarungLabDDP1), kumpulan
materi tutorial, soal, dan solusi Lab Dasar-Dasar Pemrograman 1 (Fasilkom UI 2017).
Semua materi tutorial, soal, dan solusi berasal dari penyusun upstream dan tetap
berlisensi [MIT](LICENSE). README asli ada di bagian bawah halaman ini.

## Yang ditambahkan dan diubah di fork ini

- **Penguji otomatis** (`uji/penguji.py`). Program dijalankan dengan masukan dari
  contoh soal, lalu keluarannya dibandingkan baris per baris. Ada tiga mode:
  `transkrip` (sama persis dengan tampilan terminal di soal), `keluaran`
  (prompt dan pesan pembuka diabaikan), dan `himpunan` (urutan isi set bebas).
- **Kasus uji untuk 9 soal** di `uji/kasus/`. Sebagian diambil dari contoh di
  soal, sebagian ditulis dari spesifikasi karena soalnya tidak memberi contoh.
- **Folder `latihan/`** untuk jawabanmu sendiri, terpisah dari solusi upstream.
- **CI GitHub Actions** (`.github/workflows/uji.yml`) yang memastikan semua
  solusi upstream lolos kasus uji di Python 3.10, 3.12, dan 3.13, lalu menguji
  latihan yang sudah dikerjakan.
- **Perbaikan solusi upstream** yang ternyata tidak sesuai soal saat diuji:
  - `lab07_b_d.py`: program berhenti dengan `KeyError` kalau nama driver belum
    terdaftar (soal minta pesan "tidak ada di dalam sistem"); pendapatan BenJek
    bertambah dari tarif lama saat perjalanan ditolak; kata "layanan" hilang dari
    pesan pendaftaran; baris menu menempel; `register()` memakai variabel global
    `service`, bukan parameternya.
  - `lab08_b_d.py`: nama staf belum case insensitive seperti yang diminta soal;
    format "x % progress" dan "bencoin" disamakan dengan soal.
  - `lab05_b_d.py`: soal bonus dipisah ke `lab05_b_d_bonus.py`, karena
    sebelumnya program utama langsung menjalankan bonus setelah kuis selesai.
- **Perbaikan salah ketik** di contoh keluaran `lab/08/lab08_b_d.md`
  ("direcruit", "Gaji Sementara", dan sisa teks kode asisten).

## Cara berlatih

```bash
# 1. Baca soal, misalnya lab/03/lab03_b_d.md
# 2. Tulis jawabanmu di latihan/lab03_b_d.py (tanpa membuka solusi)
# 3. Uji
python uji/penguji.py lab03_b_d

# Uji semua latihan yang sudah ada
python uji/penguji.py --semua

# Atau dengan pytest
pip install pytest
pytest                      # menguji latihan/
PENGUJI_SOLUSI=1 pytest     # menguji solusi upstream
```

Contoh pesan saat jawaban belum benar:

```
XX lab02_b_d: 0/3 kasus lulus (latihan/lab02_b_d.py)
   kasus 1: baris 2:
  diharapkan: 'Makna duniawi: B'
  didapat   : 'Makna duniawi: 1'
```

## Soal yang punya penguji

| Soal | Topik | Berkas latihan | Mode |
| --- | --- | --- | --- |
| [Lab 2 B/D](lab/02/lab02_b_d.md) | percabangan, perulangan | `latihan/lab02_b_d.py` | transkrip |
| [Lab 3 B/D](lab/03/lab03_b_d.md) | string, Caesar cipher | `latihan/lab03_b_d.py` | transkrip |
| [Lab 5 B/D](lab/05/lab05_b_d.md) | fungsi | `latihan/lab05_b_d.py` | transkrip |
| [Lab 5 B/D bonus](lab/05/lab05_b_d.md) | fungsi | `latihan/lab05_b_d_bonus.py` | transkrip |
| [Lab 6 B/D](lab/06/lab06_b_d.md) | set | `latihan/lab06_b_d.py` | himpunan |
| [Lab 7 B/D](lab/07/lab07_b_d.md) | class, dictionary | `latihan/lab07_b_d.py` | keluaran |
| [Lab 8 B/D](lab/08/lab08_b_d.md) | inheritance | `latihan/lab08_b_d.py` | keluaran |
| [Lab 9 B/D soal 1](lab/09/lab09_b_d.md) | rekursi | `latihan/lab09_b_d_1.py` | keluaran |
| [Lab 9 B/D soal 2](lab/09/lab09_b_d.md) | rekursi | `latihan/lab09_b_d_2.py` | keluaran |

Soal lain (turtle, GUI, baca-tulis berkas, dan soal yang contohnya tidak
lengkap) belum punya penguji. Menambah penguji cukup dengan membuat satu berkas
JSON baru di `uji/kasus/`; lihat berkas yang sudah ada sebagai contoh.

---

# README asli (upstream)

## [WIP] TarungLab: Dasar-Dasar Pemrograman 1

Kumpulan materi, soal, dan solusi Lab dan Tugas Pemrograman mata kuliah
Dasar-Dasar Pemrograman 1 (DDP 1) dari Tarung (Fasilkom UI 2017) untuk publik.

## Daftar Isi

### Tutorial Lab

> [`00. Persiapan`][tutorial 00]  
> [`01. Pengenalan ke IDLE`][tutorial 01]  
> [`02. Variabel, Tipe Data, dan Operator`][tutorial 02]  
> [`03. Sistem Bilangan, Percabangan, dan Perulangan`][tutorial 03]  
> [`04. String dan Slicing`][tutorial 04]  
> [`05. File dan Exception`][tutorial 05]  
> [`06. Fungsi`][tutorial 06]  
> [`07. Set dan Dictionary`][tutorial 07]  
> [`08. Class dan Pemrograman Berorientasi Objek (OOP)`][tutorial 08]  
> [`09. Inheritance`][tutorial 09]  
> [`10. Rekursi`][tutorial 10]  
> [`11. Graphical User Interface (GUI)`][tutorial 11]

<br>

### Soal dan Solusi Lab

<table>
    <thead>
        <tr>
            <th rowspan="2" colspan="1">
                No.
            </th>
            <th rowspan="2" colspan="1">
                Lab
            </th>
            <th rowspan="1" colspan="6">
                Kelas
            </th>
        </tr>
        <tr>        
            <th>A</th>
            <th>B + D</th>
            <th>C</th>
            <th>E</th>
            <th>F</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>01.</td>
            <td>Pengenalan ke IDLE</td>
            <td><a href="lab/01/lab01_a_c.md">•&nbsp;Soal</a></td>
            <td>
                <a href="lab/01/lab01_b_d.md#pertarungan-1">•&nbsp;Soal</a>
                <br>
                <a href="lab/01/lab01_b_d_s1.py">•&nbsp;Solusi</a>
            </td>
            <td><a href="lab/01/lab01_a_c.md">•&nbsp;Soal</a></td>
            <td><sup><sub>todo</sub></sup></td>
            <td>
                <a href="lab/01/lab01_f.md">•&nbsp;Soal</a>
                <br>
                <a href="lab/01/lab01_f.py">•&nbsp;Solusi</a>
            </td>
        </tr>
        <tr>
            <td>02.</td>
            <td>Variabel, Tipe Data, dan Operator</td>
            <td><a href="lab/02/lab02_a.md">•&nbsp;Soal</a></td>
            <td>
                <a href="lab/01/lab01_b_d.md#pertarungan-2">•&nbsp;Soal</a>
                <br>
                <a href="lab/01/lab01_b_d_s2.py">•&nbsp;Solusi</a>
            </td>
            <td><a href="lab/02/lab02_c.md">•&nbsp;Soal</a></td>
            <td><sup><sub>todo</sub></sup></td>
            <td>
                <a href="lab/02/lab02_f.md">•&nbsp;Soal</a>
                <br>
                <a href="lab/02/lab02_f_s1.py">•&nbsp;Solusi&nbsp;1</a>
                <br>
                <a href="lab/02/lab02_f_s2.py">•&nbsp;Solusi&nbsp;2</a>
            </td>
        </tr>
        <tr>
            <td>03.</td>
            <td>Sistem Bilangan, Percabangan, dan Perulangan</td>
            <td><a href="lab/03/lab03_a.md">•&nbsp;Soal</a></td>
            <td>
                <a href="lab/02/lab02_b_d.md">•&nbsp;Soal</a>
                <br>
                <a href="lab/02/lab02_b_d.py">•&nbsp;Solusi</a>
            </td>
            <td><a href="lab/03/lab03_c.md">•&nbsp;Soal</a></td>
            <td><sup><sub>todo</sub></sup></td>
            <td>
                <a href="lab/03/lab03_f.md">•&nbsp;Soal</a>
                <br>
                <a href="lab/03/lab03_f.py">•&nbsp;Solusi</a>
            </td>
        </tr>
        <tr>
            <td>04.</td>
            <td>String dan Slicing</td>
            <td><a href="lab/04/lab04_a.md">•&nbsp;Soal</a></td>
            <td>
                <a href="lab/03/lab03_b_d.md">•&nbsp;Soal</a>
                <br>
                <a href="lab/03/lab03_b_d.py">•&nbsp;Solusi</a>
            </td>
            <td>
                <a href="lab/04/lab04_c.md">•&nbsp;Soal</a>
                <br>
                <a href="lab/04/lab04_c.py">•&nbsp;Solusi</a>
            </td>
            <td><sup><sub>todo</sub></sup></td>
            <td>
                <a href="lab/04/lab04_f.md">•&nbsp;Soal</a>
                <br>
                <a href="lab/04/lab04_f.py">•&nbsp;Solusi</a>
            </td>
        </tr>
        <tr>
            <td>05.</td>
            <td>File dan Exception</td>
            <td><a href="lab/05/lab05_a.md">•&nbsp;Soal</a></td>
            <td>
                <a href="lab/04/lab04_b_d.md">•&nbsp;Soal</a>
                <br>
                <a href="lab/04/lab04_b_d.py">•&nbsp;Solusi</a>
            </td>
            <td><a href="lab/05/lab05_c.md">•&nbsp;Soal</a></td>
            <td><sup><sub>todo</sub></sup></td>
            <td>
                <a href="lab/05/lab05_f.md">•&nbsp;Soal</a>
                <br>
                <a href="lab/05/lab05_f.py">•&nbsp;Solusi</a>
            </td>
        </tr>
        <tr>
            <td>06.</td>
            <td>Fungsi</td>
            <td><a href="lab/06/lab06_a.md">•&nbsp;Soal</a></td>
            <td><a href="lab/05/lab05_b_d.md">•&nbsp;Soal</a>
                <br>
                <a href="lab/05/lab05_b_d.py">•&nbsp;Solusi</a>
            </td>
            <td><a href="lab/06/lab06_c.md">•&nbsp;Soal</a></td>
            <td><sup><sub>todo</sub></sup></td>
            <td><sup><sub>todo</sub></sup></td>
        </tr>
        <tr>
            <td>07.</td>
            <td>Set dan Dictionary</td>
            <td><a href="lab/07/lab07_a.md">•&nbsp;Soal</a></td>
            <td>
                <a href="lab/06/lab06_b_d.md">•&nbsp;Soal</a>
                <br>
                <a href="lab/06/lab06_b_d.py">•&nbsp;Solusi</a>
            </td>
            <td><a href="lab/07/lab07_c.md">•&nbsp;Soal</a></td>
            <td><sup><sub>todo</sub></sup></td>
            <td><sup><sub>todo</sub></sup></td>
        </tr>
        <tr>
            <td>08.</td>
            <td>Class dan Pemrograman Berorientasi Objek (OOP)</td>
            <td><a href="lab/08/lab08_a.md">•&nbsp;Soal</a></td>
            <td><a href="lab/07/lab07_b_d.md">•&nbsp;Soal</a>
                <br>
                <a href="lab/07/lab07_b_d.py">•&nbsp;Solusi</a>
            </td>
            <td><a href="lab/08/lab08_c.md">•&nbsp;Soal</a></td>
            <td><sup><sub>todo</sub></sup></td>
            <td><sup><sub>todo</sub></sup></td>
        </tr>
        <tr>
            <td>09.</td>
            <td>Inheritance</td>
            <td><a href="lab/09/lab09_a.md">•&nbsp;Soal</a></td>
            <td>
                <a href="lab/08/lab08_b_d.md">•&nbsp;Soal</a>
                <br>
                <a href="lab/08/lab08_b_d.py">•&nbsp;Solusi</a>
            </td>
            <td><a href="lab/09/lab09_c.md">•&nbsp;Soal</a></td>
            <td><sup><sub>todo</sub></sup></td>
            <td><sup><sub>todo</sub></sup></td>
        </tr>
        <tr>
            <td>10.</td>
            <td>Rekursi</td>
            <td><a href="lab/10/lab10_a.md">•&nbsp;Soal</a></td>
            <td><a href="lab/09/lab09_b_d.md">•&nbsp;Soal</a>
                <br>
                <a href="lab/09/lab09_b_d_s1.py">•&nbsp;Solusi&nbsp;1</a>
                <br>
                <a href="lab/09/lab09_b_d_s2.py">•&nbsp;Solusi&nbsp;2</a>
            </td>
            <td><a href="lab/10/lab10_c.md">•&nbsp;Soal</a></td>
            <td><sup><sub>todo</sub></sup></td>
            <td><sup><sub>todo</sub></sup></td>
        </tr>
        <tr>
            <td>11.</td>
            <td>Graphical User Interface (GUI)</td>
            <td><a href="lab/11/lab11_a.md">•&nbsp;Soal</a></td>
            <td>-</td>
            <td><a href="lab/11/lab11_c.md">•&nbsp;Soal</a></td>
            <td><sup><sub>todo</sub></sup></td>
            <td><sup><sub>todo</sub></sup></td>
        </tr>
    </tbody>
</table>

<br>

### Tugas Pemrograman

TODO

[tutorial 00]: lab_instructions/lab00.md

[tutorial 01]: lab_instructions/lab01.md

[tutorial 02]: lab_instructions/lab02.md

[tutorial 03]: lab_instructions/lab03.md

[tutorial 04]: lab_instructions/lab04.md

[tutorial 05]: lab_instructions/lab05.md

[tutorial 06]: lab_instructions/lab06.md

[tutorial 07]: lab_instructions/lab07.md

[tutorial 08]: lab_instructions/lab08.md

[tutorial 09]: lab_instructions/lab09.md

[tutorial 10]: lab_instructions/lab10.md

[tutorial 11]: lab_instructions/lab11.md
