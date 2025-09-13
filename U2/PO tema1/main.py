import csv
import numpy as np
class cabaña:
    __num__:int
    __canthab__:int
    __cantg__:int
    __cantc__:int
    __importe__:float
    def __init__(self,num,canthab,cantg,cantc,importe):
        self.__num__=num
        self.__canthab__=canthab
        self.__cantg__=cantg
        self.__cantc__=cantc
        self.__importe__=importe
    def getnum(self):
        return self.__num__
    def getcanthab(self):
        return self.__canthab__
    def getcantg(self):
        return self.__cantg__
    def getcantc(self):
        return self.__cantc__
    def getimporte(self):
        return self.__importe__
    def __str__(self):
        return f'num:{self.__num__}\n canthab:{self.__canthab__}\n cantg:{self.__cantg__}\n cantc:{self.__cantc__}\n importe:{self.__importe__}\n ___'
    def __ge__(self,other):
        capacidad= self.__cantg__ *2+ self.__cantc__
        return capacidad >= other
class reserva:
    __numres__:int
    __nom__:str
    __numasig__:int
    __fechain__:str
    __canth__:int
    __cantd__:int
    __impseña__:float
    def __init__(self,numres,nom,numasign,fechain,canth,cantd,impseña) -> None:
        self.__numres__=numres
        self.__nom__=nom
        self.__numasig__=numasign
        self.__fechain__=fechain
        self.__canth__=canth
        self.__cantd__=cantd
        self.__impseña__=impseña
    def getnumres(self):
        return self.__numres__
    def getnom(self):
        return self.__nom__
    def getnumasig(self):
        return self.__numasig__
    def getfechain(self):
        return self.__fechain__
    def getcanth(self):
        return self.__canth__
    def getcantd(self):
        return self.__cantd__
    def getimpseña(self):
        return self.__impseña__
    def __str__(self):
        return f'numres:{self.__numres__}\n nom:{self.__nom__}\n fechain:{self.__fechain__}\n canth:{self.__canth__}\n cantd:{self.__cantd__}\n impseña:{self.__impseña__}\n___'
class gestorcabaña:
    __lista__:np.ndarray
    __cantidad__:int
    __dimension__:int
    __incremento__:int
    def __init__(self):
        self.__cantidad__=0
        self.__dimension__=10
        self.__incremento__=1
        self.__lista__=np.empty(self.__dimension__,dtype=cabaña)
    def carga(self):
        archivo=open("Cabañas.csv",'r')
        reader=csv.reader(archivo, delimiter=";")
        band=True
        for fila in reader:
            if band:
                band=False
            else:
                if self.__cantidad__==self.__dimension__:
                    self.__dimension__+=self.__incremento__
                    self.__lista__.resize(self.__dimension__)
                self.__lista__[self.__cantidad__]=cabaña(int(fila[0]), int(fila[1]), int(fila[2]),int(fila[3]),float(fila[4]))
                self.__cantidad__+=1
    def calcular(self,c):
        band=False
        i=0
        while i<len(self.__lista__):
            cab = self.__lista__[i]
            reservada = gestor2.check(cab.getnum())
            if cab >= c and not reservada:
                print(f"Numero de cabaña con capacidad mayor o igual a {c}: N°{cab.getnum()} ")
            i += 1
                    
class gestorreservas:
    __lista__=list
    def __init__(self):
        self.__lista__=[]
    def carga(self):
        band=False
        archivo=open("Reservas.csv", 'r')
        reader = csv.reader(archivo, delimiter=';')
        for fila in reader:
            if not band:
                band=True
            else:
                res = reserva (int(fila[0]),str(fila[1]),int(fila[2]),str(fila[3]),int(fila[4]),int(fila[5]),float(fila[6]))
                self.__lista__.append(res)
    def check(self, num):
        k = False
        i = 0
        while i < len(self.__lista__) and not k:
            res = self.__lista__[i]
            if res.getnumres() == num:
                k = True
            i += 1
        return k
    def listar(self,f):
        i=0
        total=0
        print(f'Reservas para la fecha: {f}')
        print('Numero de cabaña: Importe diario: Cantidad de dias:   Seña:      Importe a Cobrar')
        while i < len(self.__lista__):
            res = self.__lista__[i]
            j=0
            while j<len(gestor1.__lista__):
                cab=gestor1.__lista__[j]
                if res.getfechain() == f :
                    total=cab.getimporte()*res.getcantd()-res.getimpseña()
                    print(f'     {res.getnumasig()}               {cab.getimporte()}             {res.getcantd()}         {res.getimpseña()}      {total}')
                j=j+1
            i=i+1
if __name__ == '__main__':
    band=True
    gestor1 = gestorcabaña()
    gestor2 = gestorreservas()
    gestor1.carga()
    gestor2.carga()
    while band==True:
        print('Opcion 1:\n')
        print('Opcion 2:\n')
        print('Opcion x Salir:\n')
        opcion = input('Ingrese una opcion\n')
        if opcion == '1':
            c=int(input('Ingrese cantidad de huespedes\n'))
            gestor1.calcular(c)
        if opcion == '2':
            f=str(input('Ingresar una fecha\n'))
            gestor2.listar(f)