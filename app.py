class Carro:
    def __init__(self, modelo, cor, chassi):
        self.__modelo = modelo
        self.cor = cor
        self.__chassi = chassi
        self.km = 0

    def get_chassi(self):
        print(self.__chassi)

    def set_chassi(self, novo_chassi):
        self.__chassi = novo_chassi

    def get_modelo(self):
        print(self.__modelo)

    def set_modelo(self, novo_modelo):
        self.__modelo = novo_modelo

ferrari = Carro("Spyder", "Vermelho", "9CA14P" )

ferrari.get_chassi()
print(ferrari.cor)
print(ferrari.km)
ferrari.set_chassi("ZXC12V")
ferrari.get_chassi()
ferrari.get_modelo()
ferrari.set_modelo("208")
ferrari.get_modelo()