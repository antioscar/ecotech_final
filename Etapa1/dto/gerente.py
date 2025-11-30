from Etapa1.dto.empleado import Empleado

class Gerente(Empleado):
    def __init__(self, rut, nombre, direccion, telefono, correo, fecha_contrato, salario, id_empleado=None, id_departamento=None):
        super().__init__(rut, nombre, direccion, telefono, correo, fecha_contrato, salario, id_empleado, id_departamento, rol='gerente')#super() llama al constructor de la clase padre

    def mostrar_info(self):
        return f"Gerente [ID: {self.get_id_empleado()}] {self.get_nombre()} | RUT: {self.get_rut()} | Depto: {self.get_id_departamento()} | Salario: ${self.get_salario()}"
