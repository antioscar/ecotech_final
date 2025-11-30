class Proyecto:
    def __init__(self, nombre, descripcion, fecha_inicio, id_proyecto=None, empleados_asignados=None):
        self.__id_proyecto = id_proyecto
        self.__nombre = nombre
        self.__descripcion = descripcion
        self.__fecha_inicio = fecha_inicio
        self.__empleados_asignados = empleados_asignados if empleados_asignados is not None else []

    def get_id_proyecto(self):
        return self.__id_proyecto

    def set_id_proyecto(self, id_proyecto):
        self.__id_proyecto = id_proyecto

    def get_nombre(self):
        return self.__nombre

    def set_nombre(self, nombre):
        self.__nombre = nombre

    def get_descripcion(self):
        return self.__descripcion

    def set_descripcion(self, descripcion):
        self.__descripcion = descripcion
        
    def get_fecha_inicio(self):
        return self.__fecha_inicio

    def set_fecha_inicio(self, fecha_inicio):
        self.__fecha_inicio = fecha_inicio

    def get_empleados_asignados(self):
        return self.__empleados_asignados

    def set_empleados_asignados(self, empleados_asignados):
        self.__empleados_asignados = empleados_asignados