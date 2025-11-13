def is_prima(angka: int) -> bool:
    """Fungsi untuk memeriksa apakah suatu angka adalah bilangan prima."""
    if angka <= 1:
        return False
    for i in range(2, int(angka ** 0.5) + 1):
        if angka % i == 0:
            return False
    return True


def tampilkan_hasil(angka: int) -> None:
    """Fungsi untuk menampilkan hasil apakah angka prima atau bukan."""
    if is_prima(angka):
        print(f"{angka} adalah bilangan Prima")
    else:
        print(f"{angka} bukanlah bilangan Prima")


# Program utama
if __name__ == "__main__":
    try:
        angka_input = int(input("Masukkan angka: "))
        tampilkan_hasil(angka_input)
    except ValueError:
        print("Input tidak valid! Harap masukkan angka bulat.")
