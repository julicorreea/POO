from Cliente import cliente
import csv
class gestorcliente:
    __lista__=list
    def __init__(self):
        self.__lista__ = []
    def carga(self):
        with open("ClientesAbril2024.csv", 'r') as archivo:
            reader = csv.reader(archivo, delimiter=';')
            next(reader)
            for fila in reader:
                client = cliente(fila[0], fila[1], fila[2], fila[3], float(fila[4]))
                self.__lista__.append(client)
                             