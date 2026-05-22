class Kino:
    def __init__(self, nom, reyting):
        self.nom = nom
        self.__reyting = reyting

    def get_reyting(self):
        return self.__reyting

    def set_reyting(self, reyting):
        if 1 <= reyting <= 10:
            self.__reyting = reyting
            print("Reyting yangilandi")
        else:
            print("Noto'g'ri reyting")


k1 = Kino("Avatar", 9)
print(k1.get_reyting())
