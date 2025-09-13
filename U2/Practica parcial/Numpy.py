import numpy as np
'''class Generica:
    __nom:str
    __dni:str
    __edad:int  
    def __gt__(self,dni):
        return (self.__dni < dni)
    def __init__(self, dni, nom,edad):
        self.__nom = np.array(nom) 
        self.__dni = np.array(dni) #creamos el arreglo
        self.__edad = np.array(edad)
    def orden(self): #en este caso vamos a ordenar por dni  
        np.sort(self.__dni)
        arr_ordenado = np.sort (self.__dni)#ordenamos el arreglo
        return arr_ordenado
if __name__=='__main__':
    persona1 = Generica ('Correa Juliana',45885958,21)
    persona2 = Generica ('Perez Miguel',17637493,58)
    persona3 = Generica ('Videla Pechi',21016604,39)
    ordena1 = persona1.orden()
    ordena2 = persona2.orden()
    ordena3 = persona3.orden()
    print("Arreglo original:", object._Generica)  # Accedemos al arreglo
    print("Arreglo ordenado:", ordena1,ordena2,ordena3)  #Mostramos el arreglo ordenado'''

'''class Generica:
    def __init__(self, dni, nom, edad):
        self.__nom = nom
        self.__dni = np.array(dni) if isinstance(dni, list) else np.array([dni]) # Convertir a array si es una lista
        self.__edad = edad
    
    def __gt__(self, other):
        return self.__dni > other.__dni
    
    def orden(self):  
        arr_ordenado = np.sort(self.__dni)
        return arr_ordenado

if __name__=='__main__':
    persona1 = Generica([45885958], 'Correa Juliana', 21)  # Ahora dni es una lista
    persona2 = Generica([17637493], 'Perez Miguel', 58)    # Ahora dni es una lista
    persona3 = Generica([21016604], 'Videla Pechi', 39)    # Ahora dni es una lista
    ordena1 = persona1.orden()
    ordena2 = persona2.orden()
    ordena3 = persona3.orden()
    print("Arreglo original de persona1:", persona1.__dni)  
    print("Arreglo ordenado de persona1:", ordena1)  
    print("Arreglo original de persona2:", persona2.__dni)  
    print("Arreglo ordenado de persona2:", ordena2)  
    print("Arreglo original de persona3:", persona3.__dni)  
    print("Arreglo ordenado de persona3:", ordena3) '''


''' class Generica:
    __nom:list
    __dni:list
    __edad:list
    def __init__(self, dni, nom,edad):
        self.__nom = np.array(nom) 
        self.__dni = np.array(dni) #creamos el arreglo
        self.__edad = np.array(edad)
    if __name__=='__main__':
        persona1 = Generica(45885958, 'Correa Juliana', 21) 
        persona2 = Generica(17637493, 'Perez Miguel', 58)  
        persona3 = Generica(17637493, 'Perez Miguel', 58) '''
 

'''class Generica:
    def __init__(self, arreglo):
        self.__arreglo =  np.array (arreglo) #creamos el arreglo
    def ordenar(self):
        self.__arreglo.sort()#ordenamos el arreglo
if __name__=='__main__':
    object = Generica (arreglo=([8,5,4,3,7,1,2,6]))
    ordena = object.ordenar()
    print("Arreglo ordenado:", object._Generica__arreglo)  # Accedemos al arreglo ya ordenado directamente'''
    
import numpy as np
class Generica:
    def __init__(self, a,b):
        self.__a =  np.array (a)
        self.__b = np.array (b)
    def unir(self):
        u= np.concatenate ((self.__a,self.__b), axis=0)#unimos los arreglos
        return u
if __name__=='__main__':
    object1 = Generica (a=[[45885958, 'Correa Juliana', 21],[17637493, 'Videla Pechi', 42]],b=[[17637493, 'Perez Miguel', 58],[30987332, 'Salazar Samuel', 36]])
    union = object1.unir()
    print ("Arreglo unido\n",union)

'''#vamos a unir multidimensionalmente
#creamos dos arreglos, uno de dos dimensiones
a = np.array([[1,2,3],[4,5,6]])
#y uno unidimensional
b = np.array ([[7,8,9]])
#vamos a unirlos a lo largo del eje 0(filas)
union = np.concatenate((a, b), axis=0)
print("Arreglo concatenado a lo largo del eje 0:\n", union)


import numpy as np
#vamos a unir multidimensionalmente
#creamos dos arreglos, uno de dos dimensiones
a = np.array([[1,2],[5,6]])
#y uno unidimensional
b = np.array ([[6],[7]])
#vamos a unirlos a lo largo del eje 1(columnas)
union = np.concatenate((a, b), axis=1)
print("Arreglo concatenado a lo largo del eje 1:\n", union)'''

'''import numpy as np
#vamos a unir multidimensionalmente
class Generica:
    def __init__(self, a, b):
        #creamos dos arreglos, uno de dos dimensiones
        self.__a =  np.array (a) 
        #y uno unidimensional
        self.__b =  np.array (b)
    def unir(self):
        #vamos a unirlos a lo largo del eje 1(columnas)
        u= np.concatenate ((self.__a,self.__b))#unimos los arreglos
        return u
if __name__=='__main__':    
    object = Generica(a=[[1,2,3],[4,5,6]], b=[[7,8,9]])
    u = object.unir()
    print ("Arreglo unido\n",u)'''

