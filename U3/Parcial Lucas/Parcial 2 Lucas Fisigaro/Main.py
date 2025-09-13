from claseVehiculo import Vehiculo
from claseAutobus import Autobus
from GestorLista import GestorVehiculos
from claseVan import Van
def test(e):
    band=False
    while not band:
        opc=int(input("INGRESE OPCION(1-2-3-4), 0 Para finalizar: "))
        if opc==0:
            band=True
        elif opc==1:
            e.agregar()
        elif opc==2:
            e.buscar()
        elif opc==3:
            e.cantidadvehiculos()
        elif opc==4:
            e.listar()
            
    
    
if __name__=="__main__":
    e=GestorVehiculos()
    e.carga()
    test(e)
    