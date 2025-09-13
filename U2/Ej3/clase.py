class Gestor:
    __fila__ = 5
    __columnas__ = 7
    __lista__ = []

    def __init__(self):
        for i in range(self.__fila__): #cereo la lista
            self.__lista__.append([0] * self.__columnas__)
        print(self.__lista__)
    def carga(self, dia, sucursal, importe):
        self.__lista__[dia - 1][sucursal - 1] += importe
        print(self.__lista__)
    def sumar(self,sucursal):
        aux=0
        for i in range (self.__columnas__):
            aux+=self.__lista__[sucursal-1][i]
        print(aux)
    def maximo(self,dia):
        aux1=0
        aux2=0
        for i in range(self.__fila__):
            if self.__lista__[i][dia-1]>aux2:
                aux2 = self.__lista__[i][dia-1]
                aux1=i
        print (aux1+1)
    def menor(self):
        arr=[]
        for i in range (self.__fila__):
            arr.append(0)
        for i in range(self.__fila__):
            for j in range (self.__columnas__):
                arr[i]+=self.__lista__[i][j]
        monto=0
        indice=0
        print(arr)
        for i in range (self.__fila__):
            if monto<arr[i-1]:
                monto=arr[i-1]
                indice=i
        print(indice+1)
    def montototal (self):
        monto=0
        for i in range (self.__fila__):
            for j in range(self.__columnas__):
                monto+=self.__lista__[i][j]
        print(monto)