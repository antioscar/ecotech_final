class Persona:
    def __init__(self, rut, nombre, direccion, telefono, correo):
        self.__rut = rut
        self.__nombre = nombre
        self.__direccion = direccion
        self.__telefono = telefono
        self.__correo = correo

    def get_rut(self):
        return self.__rut

    def set_rut(self, rut):
        self.__rut = rut

    def get_nombre(self):
        return self.__nombre

    def set_nombre(self, nombre):
        self.__nombre = nombre

    def get_direccion(self):
        return self.__direccion

    def set_direccion(self, direccion):
        self.__direccion = direccion

    def get_telefono(self):
        return self.__telefono

    def set_telefono(self, telefono):
        self.__telefono = telefono
        
    def get_correo(self):
        return self.__correo

    def set_correo(self, correo):
        self.__correo = correo

    def mostrar_info(self):
        return f"Persona: {self.__nombre} | RUT: {self.__rut} | Correo: {self.__correo}"