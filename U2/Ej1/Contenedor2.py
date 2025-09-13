from Ej1 import cajadeahorro
class Contenedor:
    def __init__(self):
        self.__arreglo__=[]
        self.__tamano__=3
    def carga(self):
        for i in range (self.__tamano__):
            nrodecuenta = input("Numero de cuenta:\n")
            cuil = input("Cuil (con guiones)\n")
            apellido = input("Apellido:\n")
            nombre = input('Nombre:\n')
            saldo = 0
            caja = cajadeahorro(nrodecuenta, cuil, apellido, nombre, saldo)
            self.__arreglo__.append(caja)
    def mostrardatos(self,ncuil):
        for caja in range (self.__arreglo__):
            if ncuil == caja.retornarcuil:
                print(caja.retornarcuil())
                print(caja.retornarnombre())
                print(caja.retornarapellido())
            else:
                print("Cuil no encontrado")
if __name__=='__main__':
    salida=Contenedor()
    salida.carga()
    cuil = input ("Ingrese cuil\n")
    salida.mostrardatos(cuil)
