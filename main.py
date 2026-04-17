# 1
class Talaba:
    def __init__(self, ism, familiya, kurs, universitet):
        self.ism = ism
        self.familiya = familiya
        self.kurs = kurs
        self.universitet = universitet

    def get_fullname(self):
        print(f"{self.ism} {self.familiya}")

    def get_info(self):
        print(f"{self.ism} {self.familiya} {self.kurs} {self.universitet}")

a = Talaba("Azamat", "Tojiyev", 2, "Tatu")
a.get_fullname()

a.get_info()

# 2
class  Kitob:
    def __init__(self, nomi, muallif, sahifa_soni, narx):
        self.nomi = nomi
        self.muallif = muallif
        self.sahifa_soni = sahifa_soni
        self.narx = narx

    def get_summary(self):
        print(f"{self.nomi} {self.muallif} {self.sahifa_soni}")


    def is_expensive(self,limit):
        if self.narx > limit:
            print("Qimmat")
        else:
            print("Arzom")

a = Kitob("Cholpon", "Abdulla Qahhor", 6577, 500)
a.get_summary()

a.is_expensive(4900)

# 3
class Avtomobil:
    def __init__(self, model, rang, yil, narx):
        self.model = model
        self.rang = rang
        self.yil = yil
        self.narx = narx

    def info(self):
        print(f"{self.model}, {self.rang}, {self.yil}, {self.narx}")

    def get_age(self ,current_year):
        print(f"mashina yili: {self.yil - current_year}")

a = Avtomobil("cobal", "oq", 2020, 88888)
a.info()

a.get_age(99)

# 4
class  Telefon:
    def __init__(self, brand, model, xotira, narx):
        self.barnd = brand
        self.model = model
        self.xotira = xotira
        self.narx = narx

    def call(self, raqamingiz):
        print(f"Sizga {raqamingiz} qo'ng'iroq qilmoqda")

    def get_price_with_discount(self ,percent):
        print(self.narx - (self.narx * percent / 100))


a = Telefon("apple", "IPhone", 250, 2500)
a.call(998909999)

a.get_price_with_discount(3)

# 5
class BankAccount:
    def __init__(self, ism, balans, karta_raqam):
        self.ism = ism
        self.balans = balans
        self.karta_raqam = karta_raqam

    def deposit(self, amount):
        self.balans += amount
        print(f"Balans: {self.balans}")

    def withdraw(self, amount):
        self.balans -= amount
        print(f"Balans: {self.balans}")

    def check(self):
        print(f"Hozirgi Balans: {self.balans}")


a = BankAccount("Bunyod Shokirov", 1000000000, "97*******9870")
a.check()
a.deposit(100000000)
a.withdraw(10000000000)

a.check()

# 6
class  Oqituvchi:
    def __init__(self, ism, fan, tajriba_yili, oylik):
        self.ism = ism
        self.fan = fan
        self.tajriba_yili = tajriba_yili
        self.oylik = oylik

    def  increase_salary(self ,percent):
        print(self.oylik + (self.oylik * percent / 100))

    def get_info(self):
        print(self.ism, self.fan, self.tajriba_yili, self.oylik)

a = Oqituvchi("Azamat", "IT", 10, 20000010011)
a.increase_salary(100)
a.get_info()
