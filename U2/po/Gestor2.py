import csv
from Movimiento import movimiento
class gestormovimiento:
    __lista__=list
    def __init__(self):
        self.__lista__ = []
    def carga(self):
        with open("MovimientosAbril2024.csv", 'r') as archivo:
            reader = csv.reader(archivo, delimiter=';')
            next(reader)
            for fila in reader:
                mov = movimiento(fila[0], fila[1], fila[2], fila[3], float(fila[4]))
                self.__lista__.append(mov)
    def actualizar(self, dni_cliente, gestor1):
        band1=False               
        i=0
        while not band1 and i<len(gestor1.__lista__):
            cli = gestor1.__lista__[i]
            if cli.getdni() == dni_cliente:
                band1=True
                print(f"Cliente: {cli.getap()} {cli.getnom()} Número de tarjeta: {cli.getnumt()}")
                print(f"Saldo anterior: {cli.getsaldo():.2f}")
                print("Movimientos")
                total_creditos = 0
                total_pagos = 0
                j=0
                while j<len(self.__lista__):
                    movi =self.__lista__[j]
                    if movi.getnumtar() == cli.getnumt():
                        print(f"{movi.getfecha()} {movi.getdescrip()} {movi.getimporte():.2f} {movi.gettipom()}")
                        if movi.gettipom() == 'C':
                            total_creditos += movi.getimporte()
                        elif movi.gettipom() == 'P':
                            total_pagos += movi.getimporte()
                    j+=1
                saldo_actualizado = cli.getsaldo() + total_creditos - total_pagos
                print(f"Saldo actualizado: {saldo_actualizado:.2f}")
            i+=1
        if not band1:
            print("Cliente no encontrado.")
            
    def buscar(self, n ,gestor1):
        band1=False
        i=0
        while not band1 and i<len(gestor1.__lista__):
            cli=gestor1.__lista__[i]
            if cli.getnumt()==n:
                band1=True
            else: 
                i+=1
        if band1:
            j=0
            while j<len(self.__lista__):
                mov=self.__lista__[j]
                if mov.getnumtar() ==n:
                    print("El cliente: ")
                    print(f"Apellido y Nombre: {cli.getap()}, {cli.getnom()} -> Tuvo Movimientos en Abril")  
                    return
                j+=1
            else: 
                print("El cliente: ")
                print(f"Apellido y Nombre: {cli.getap()}, {cli.getnom()} -> No tuvo Movimientos en Abril")
    def __lt__(self, other):
        return self.getnumtar() < other.getnumtar()
    