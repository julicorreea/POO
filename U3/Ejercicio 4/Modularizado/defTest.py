from claseLista import Lista
def test():
    lista=Lista()
    lista.cargar()
    bandera=False
    while bandera==False:
        print("""
                                    Menú De Opciones
                    -->[1] Listar publicaciones cargadas
                    -->[2] Dada una posición de la lista: Mostrar por pantalla qué tipo de publicación se encuentra almacenada endicha posición 
                    -->[3] Mostrar la cantidad de publicaciones de cada tipo.
                    -->[0] SALIR""")
        
        opcion=int(input("Ingresa la opcion: "))
        if opcion==1:
            lista.listar()
        if opcion==2:
            pos=int(input("Ingrese la posicion de la lista: "))
            lista.mostrarPOS(pos)
        if opcion==3:
            lista.cantidad()
        if opcion==0:
            bandera=True
            