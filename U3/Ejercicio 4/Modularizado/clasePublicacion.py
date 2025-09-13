class Publicaciones: 
    __titulo:str
    __categoria:str
    __precio:float
    def __init__(self,titulo,catego,precio):
        self.__titulo=titulo
        self.__categoria=catego
        self.__precio=precio
    def gettitulo (self):
        return self.__titulo
    def getcategoria (self):
        return self.__categoria
    def getprecio(self):
        return self.__precio
    def __str__(self) -> str:
        return f'TITULO: {self.__titulo}, CATEGORIA: {self.__categoria}, PRECIO: {self.__precio}'
    def mostrar (self): 
        print(f"---{self.__categoria}---, Titulo: {self.__titulo} , Precio: ${self.__precio}")