from Etapa1.dto.persona import Persona

class Empleado(Persona):
    def __init__(self, rut, nombre, direccion, telefono, correo, fecha_contrato, salario, id_empleado=None, id_departamento=None, rol='empleado'):
        super().__init__(rut, nombre, direccion, telefono, correo)
        
        self.__id_empleado = id_empleado
        self.__fecha_contrato = fecha_contrato
        self.__salario = salario
        self.__id_departamento = id_departamento
        self.__rol = rol

    def get_id_empleado(self):
        return self.__id_empleado
    
    def set_id_empleado(self, id_empleado):
        self.__id_empleado = id_empleado

    def get_fecha_contrato(self):
        return self.__fecha_contrato

    def set_fecha_contrato(self, fecha_contrato):
        self.__fecha_contrato = fecha_contrato

    def get_salario(self):
        return self.__salario

    def set_salario(self, salario):
        if salario >= 0:
            self.__salario = salario
        else:
            print("El salario no puede ser menor o igual a 0.")

    def get_id_departamento(self):
        return self.__id_departamento

    def set_id_departamento(self, id_departamento):
        self.__id_departamento = id_departamento

    def get_rol(self):
        return self.__rol

    def set_rol(self, rol):
        self.__rol = rol

    # Polimorfismo
    def mostrar_info(self):
        return f"Empleado [ID: {self.__id_empleado}] {self.get_nombre()} | RUT: {self.get_rut()} | Depto: {self.__id_departamento} | Rol: {self.__rol} | Salario: ${self.__salario}"