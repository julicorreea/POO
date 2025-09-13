from gestorCabaña import gestorCabaña
from gestorReserva import gestorReserva

class menu:
    def __init__(self, a, b) -> None:
        k=True
        print("""
            a. Mostrar el o los números de las cabañas que tienen una capacidad igual o mayor a la cantidad ingresada y no tienen ninguna reserva registrada.
            b. Ingresar una fecha y emitir un listado con las reservas cuya fecha de inicio del hospedaje sea igual a la ingresada.
            c. Salir
        """)
        while k:
            op=input("Ingrese opcion: ")
            if op=="a":
                a.Capacidad(b)
            elif op=="b":
                b.mostrarFechas(a)
            elif op=="c":
                k=False
            else:
                print("Opcion incorrecta.")
