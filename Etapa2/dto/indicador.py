class Indicador:
    """
    Clase para manejar los datos económicos (UF, Dolar, etc.)
    que traemos desde la API externa.
    """
    def __init__(self, nombre, valor, fecha, origen="mindicador.cl", id_indicador=None):
        self.__id_indicador = id_indicador
        self.__nombre = nombre
        self.__valor = valor
        self.__fecha = fecha
        self.__origen = origen

    def get_nombre(self):
        return self.__nombre
    def get_valor(self):
        return self.__valor
    def get_fecha(self):
        return self.__fecha
    def get_origen(self):
        return self.__origen
    def mostrar_datos(self):
        return f"Indicador: {self.__nombre} | Valor: ${self.__valor} | Fecha: {self.__fecha}"