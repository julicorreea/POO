class cajadeahorro:
    __nrodecuenta:str
    __cuil:str
    __apellido:str
    __nombre:str
    __saldo:float
    def __init__(self, nrodecuenta, cuil, apellido, nombre, saldo):
        self.__nrodecuenta=nrodecuenta
        self.__cuil=cuil
        self.__apellido=apellido
        self.__nombre=nombre
        self.__saldo=saldo
    def mostrar_Datos(self):
        print("\nNumero de cuenta:{}, \nCuil:{}, \nApellido:{}, \nNombre:{}, \nSaldo:{}".format(self.__nrodecuenta, self.__cuil, self.__apellido, self.__nombre, self.__saldo))      
    def extraer(self, importe):
        if  importe <= self.__saldo:
            self.__saldo-=importe
            print(f"se han extraido {importe} pesos. Saldo restante:{self.__saldo}")
        else :
            print(f"no es posible extraer {importe} pesos")
    def depositar(self, importe):
        if importe > 0 :
            self.__saldo+=importe
            print(f"se han ingresado {importe} pesos. Saldo actual:{self.__saldo}")
        else :
            print(f"no es posible ingresar {importe} pesos")
    def validar_cuil(self):
        if len(self.__cuil)!=13 or self.__cuil[2]!= "-" or self.__cuil[11]!="-":
            print("FALSO")
            return False
        else:
            array=[5,4,3,2,7,6,5,4,3,2]
            self.__cuil=self.__cuil.replace("-", "")
            aux=0
            for i in range(10):
                aux += int(self.__cuil[i])*array[i]
                print(("for:{}").format(aux))
        aux= 11-(aux % 11)
        print(("El codigo es de: {}").format(aux))
        if (self.__cuil[10]) == str(aux):
            print("el digito verificador es correcto")
        else:
            print("el digito verificador es INCORRECTO")  
    def retornarcuil(self):
        return self.__cuil
    def retornarnombre(self):
        return self.__nombre
    def retornarapellido(self):
        return self.__apellido

    