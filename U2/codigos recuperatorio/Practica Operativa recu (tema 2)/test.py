from gestocancha import GestorCanchas
from gestoraquiler import GestorAlquiler

def test():
    gc=GestorCanchas()
    ga=GestorAlquiler()
    gc.cargar()
    ga.cargar()
    ga.ordenar()
    bandera=False
    while bandera==False:
        print("-----------------Menú de opciones-----------------------")
        print("Opción 1: Listado")
        print("Opción 2: Minutos totales de alquiler de una cancha")
        print("Opción 3: Mostrar")
        print("Opción 4: SALIR")
        opcion=int(input("Ingrese la opción: "))
        if opcion==1:
            ga.emitirlistado(gc)
        if opcion==2:
            id=str(input("Ingrese el ID de cancha: "))
            ga.mostrar_total_minutos(id)
        if opcion==3:
            print("Se mostrara el listado del Gestor Canchas\n")
            gc.mostrar()
            print("Se mostrara el listado del Gestor Alquiler\n")
            ga.mostrar()
        if opcion==4:
            print("Bai")
            bandera=True
    
