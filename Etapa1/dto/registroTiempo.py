class RegistroTiempo:
    def __init__(self, fecha, horas, descripcion, id_empleado, id_proyecto, id_registro=None):
        self.__id_registro = id_registro
        self.__fecha = fecha
        self.__horas = horas
        self.__descripcion = descripcion
        self.__id_empleado = id_empleado
        self.__id_proyecto = id_proyecto

    def get_id_registro(self):
        return self.__id_registro

    def set_id_registro(self, id_registro):
        self.__id_registro = id_registro

    def get_fecha(self):
        return self.__fecha

    def set_fecha(self, fecha):
        self.__fecha = fecha

    def get_horas(self):
        return self.__horas

    def set_horas(self, horas):
        self.__horas = horas

    def get_descripcion(self):
        return self.__descripcion

    def set_descripcion(self, descripcion):
        self.__descripcion = descripcion

    def get_id_empleado(self):
        return self.__id_empleado

    def set_id_empleado(self, id_empleado):
        self.__id_empleado = id_empleado

    def get_id_proyecto(self):
        return self.__id_proyecto

    def set_id_proyecto(self, id_proyecto):
        self.__id_proyecto = id_proyecto