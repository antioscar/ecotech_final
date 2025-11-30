class Departamento:
    def __init__(self, nombre, id_gerente=None, id_departamento=None, nombre_gerente=None):
        self.__id_departamento = id_departamento
        self.__nombre = nombre
        self.__id_gerente = id_gerente
        self.__nombre_gerente = nombre_gerente

    def get_id_departamento(self):
        return self.__id_departamento
    
    def set_id_departamento(self, id_departamento):
        self.__id_departamento = id_departamento

    def get_nombre(self):
        return self.__nombre

    def set_nombre(self, nombre):
        self.__nombre = nombre

    def get_id_gerente(self):
        return self.__id_gerente

    def set_id_gerente(self, id_gerente):
        self.__id_gerente = id_gerente

    def get_nombre_gerente(self):
        return self.__nombre_gerente

    def set_nombre_gerente(self, nombre_gerente):
        self.__nombre_gerente = nombre_gerente