import csv
import numpy as np
class cliente:
    __nom__:str
    __ap__:str
    __dni__:str
    __numt__:int
    __saldo__:str
    def __init__(self, nom, ap, dni, numt, saldo):
        self.__nom__ = nom
        self.__ap__ = ap
        self.__dni__ = dni
        self.__numt__ = numt
        self.__saldo__ = saldo

    def __str__(self):
        return f'nom:{self.__nom__}\n ap:{self.__ap__}\n dni:{self.__dni__}\n numt:{self.__numt__}\nsaldo:{self.__saldo__}\n ___'
    def getnom(self):
        return self.__nom__
    def getap(self):
        return self.__ap__
    def getdni(self):
        return self.__dni__
    def getnumt(self):
        return self.__numt__
    def getsaldo(self):
        return self.__saldo__
    
class movimiento:
    __numtar__:int
    __fecha__:str
    __descrip__:str
    __tipom__:str
    __importe__:float
    def __init__(self, numtar, fecha, descrip, tipom, importe):
        self.__numtar__ = numtar
        self.__fecha__ = fecha
        self.__descrip__ = descrip
        self.__tipom__ = tipom
        self.__importe__ = importe

    def __str__(self):
        return f'numtar:{self.__numtar__}\n fecha:{self.__fecha__}\n descrip:{self.__descrip__}\n tipom:{self.__tipom__}\nimporte:{self.__importe__}\n ___'
    def getnumtar(self):
        return self.__numtar__
    def getfecha(self):
        return self.__fecha__
    def getdescrip(self):
        return self.__descrip__
    def gettipom(self):
        return self.__tipom__
    def getimporte(self):
        return self.__importe__
    def __lt__(self, other):
        return self.__numtar__ < other.__numtar__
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
                
    def actualizar(self, dni_cliente):
        band1=False               
        i=0
        while not band1 and i<len(gestor1.__lista__):
            print('hola')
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
            
    def buscar(self, n):
        band1=False
        i=0
        while not band1 and i<len(gestor1.__lista__):
            print('hola')
            cli=gestor1.__lista__[i]
            if cli.getnumt()==n:
                print('entro1')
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
    
if __name__ == '__main__':
    band=True
    gestor1 = gestorcliente()
    gestor2 = gestormovimiento()
    gestor1.carga()
    gestor2.carga()
    
    while band==True:
        print('Opcion 1: Actualizar Saldo\n')
        print('Opcion 2: Buscar numero de tarjeta\n')
        print('Opcion 3:Ordenar\n')
        print('Opcion : Salir\n')
        opcion = input('Ingrese una opcion\n')

        if opcion == '1':
            d = input('Ingrese un dni\n')
            gestor2.actualizar(d)
        if opcion =='2':
            n=input('Ingrese un numero de tarjeta\n')
            gestor2.buscar(n)
        if opcion =='3':
            gesmovordenado= sorted(gestor2.__lista__)
            for gestor2 in gesmovordenado:
                print(f"Nro Tarjeta: {gestor2.getnumtar()}, Fecha: {gestor2.getfecha()}, Desc: {gestor2.getdescrip()}")