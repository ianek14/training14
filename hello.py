
def przywitaj(imie):
    return f"Cześć, {imie}!"


def main():
    imiona = ["Ala", "Bartek"] 
    print("Witaj w programie!")
    print("Witaj w programie")
    print("witaj w programie na branhu drugim")
    for imie in imiona:
        print(przywitaj(imie))


if __name__ == "__main__":
    main()