
import csv

class Avtobus:
    def __init__(self, nomi, joylar_soni):
        self.nomi = nomi
        self.joylar_soni = joylar_soni
        self.band_joylar = []

    def joy_band_qilish(self, joy):
        if joy < 1 or joy > self.joylar_soni:
            print("Bunday o'rindiq mavjud emas!")
        elif joy in self.band_joylar:
            print("Bu joy band!")
        else:
            self.band_joylar.append(joy)
            print("Joy muvaffaqiyatli band qilindi!")


class Chipta:
    def __init__(self, ism, avtobus, joy, narx):
        self.ism = ism
        self.avtobus = avtobus
        self.joy = joy
        self.narx = narx

    def saqlash(self):
        with open("chiptalar.csv", "a", newline="",
                  encoding="utf-8") as fayl:
            writer = csv.writer(fayl)
            writer.writerow([
                self.ism,
                self.avtobus,
                self.joy,
                self.narx
            ])


avtobus = Avtobus("Toshkent-Samarqand", 20)

while True:
    print("\n1. Chipta sotib olish")
    print("2. Band joylarni ko'rish")
    print("3. Chiqish")

    tanlov = input("Tanlang: ")

    if tanlov == "1":
        ism = input("Ismingiz: ")
        joy = int(input("O'rindiq raqami: "))

        if 1 <= joy <= avtobus.joylar_soni and joy not in avtobus.band_joylar:
            avtobus.joy_band_qilish(joy)

            chipta = Chipta(
                ism,
                avtobus.nomi,
                joy,
                50000
            )
            chipta.saqlash()
            print("Chipta narxi: 50000 so'm")
        else:
            print("O'rindiq band yoki noto'g'ri!")

    elif tanlov == "2":
        print("Band joylar:", avtobus.band_joylar)

    elif tanlov == "3":
        print("Dastur tugadi!")
        break

    else:
        print("Noto'g'ri tanlov!")
