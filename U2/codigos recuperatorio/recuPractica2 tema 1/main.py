from gestorCabaña import gestorCabaña
from gestorReserva import gestorReserva
from menu import menu

a=gestorCabaña()
b=gestorReserva()
a.carga()
b.carga()
menu(a, b)
