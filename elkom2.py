def get_ordinal_suffix(angka: int) -> str:
    """Mengembalikan akhiran (suffix) ordinal berdasarkan angka."""
    # Pengecualian untuk 11, 12, 13
    if 10 <= angka % 100 <= 13:
        return "th"
    
    # Menentukan akhiran berdasarkan digit terakhir
    last_digit = angka % 10
    if last_digit == 1:
        return "st"
    elif last_digit == 2:
        return "nd"
    elif last_digit == 3:
        return "rd"
    else:
        return "th"


def tampilkan_ordinal():
    """Menjalankan program utama ordinal number."""
    print("Ordinal Number")
    print("Ketik 0 untuk menghentikan program")

    while True:
        try:
            angka = int(input("Masukkan angka: "))
            suffix = get_ordinal_suffix(angka)
            print(f"({angka}, '{suffix}')")

            if angka == 0:
                print("Terima kasih telah menggunakan program saya.")
                break
        except ValueError:
            print("Input tidak valid! Harap masukkan angka bulat.")


# Program utama
if __name__ == "__main__":
    tampilkan_ordinal()
