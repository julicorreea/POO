import csv
class edificio:
    __id__:int
    __nom__:str
    __direc__:str
    __nomempr__:str
    __cantp__:int
    __cantd__:int
    def __init__(self,id, nom, direc, nomempr, cantp, cantd):
        self.__id__=id
        self.__nom__=nom
        self.__direc__=direc
        self.__nomempr__=nomempr
        self.__cantp__=cantp
        self.__cantd__=cantd
    def getid(self):
        return self.__id__
    def getnom(self):
        return self.__nom__
    def getdirec(self):
        return self.__direc__
    def getnomempr(self):
        return self.__nomempr__
    def getcantp(self):
        return self.__cantp__
    def getcantd(self):
        return self.__cantd__
class departamento:
    __iden__:int
    __nomprop__:str
    __nump__:int
    __numd__:int
    __canth__:int
    __cantb__:int
    __sup__:float
    def __init__(self,iden,nom,nump,numd,canth,cantb,sup):
        self.__iden__=iden
        self.__nomprop__=nom
        self.__nump__=nump
        self.__numd__=numd
        self.__canth__=canth
        self.__cantb__=cantb
        self.__sup__=sup
    def getid(self):
        return self.__id__
    def getnom(self):
        return self.__nom__
    def getdirec(self):
        return self.__direc__
    def getnomempr(self):
        return self.__nomempr__
    def getcantp(self):
        return self.__cantp__
    def getcantd(self):
        return self.__cantd__   
class gestoredificio:
    __lista__=list
    def __init__(self):
        self.__lista__=[]
    def carga(self):
        band=False
        archivo=open("EdificioNorte.csv", 'r')
        reader = csv.reader(archivo, delimiter=';')
        for fila in reader:
            if not band:
                band=True
            else:
                edi = edificio (int(fila[0]),str(fila[1]),str(fila[2]),str(fila[3]),int(fila[4]),int(fila[5]))
                self.__lista__.append(edi)
if __name__ == '__main__':
    band=True
    gestor1 = gestoredificio()
    gestor1.carga()
    while band==True:
        print('Opcion 1:\n')
        print('Opcion 2:\n')
        print('Opcion x Salir:\n')
        opcion = input('Ingrese una opcion\n')
        
        if opcion =='1':
        if opcion =='2':
        if opcion == 'x':
            band=False