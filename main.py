def hitung_luas_persegi(panjang, lebar):
    luas = panjang * lebar
    return luas


def tampilkan_hasil():
    panjang = 10
    lebar = 5

    hasil = hitung_luas_persegi(panjang, lebar)

    print("Program Menghitung Luas Persegi Panjang")
    print("Panjang:", panjang)
    print("Lebar:", lebar)
    print("Luas:", hasil)


if __name__ == "__main__":
    tampilkan_hasil()
