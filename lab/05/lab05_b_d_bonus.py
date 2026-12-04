'''
Program Mini-Kuis DDP1 (soal bonus)
Sama seperti lab05_b_d.py, tetapi keempat soal dimasukkan oleh user.
Dipisah dari lab05_b_d.py supaya kedua program bisa diuji sendiri-sendiri.
'''


def cetak_pertanyaan(urutan, angka_biner):
    '''
    Mencetak pertanyaan
    '''
    print("Soal {}: Berapakah angka desimal dari bilangan biner {}?"
          .format(urutan, angka_biner))


def cek_jawaban(jawaban, angka_biner):
    '''
    Mengecek kebenaran jawaban
    '''
    return jawaban == int(angka_biner, 2)


def main_bonus():
    '''
    Program bonus
    '''
    print("Selamat datang di Mini Kuis DDP-1: Sistem Bilangan!")
    # Meminta input soal
    list_soal = input("Masukkan 4 soal: ").split()
    skor = 0

    for i, soal in enumerate(list_soal):
        cetak_pertanyaan(i + 1, soal)
        jawaban = int(input("Jawab: "))
        if cek_jawaban(jawaban, soal):
            skor += 25

    print("Skor akhir: {}".format(skor))


if __name__ == '__main__':
    main_bonus()
