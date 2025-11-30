import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from Database.conexion import ConexionDB
from Etapa1.dto.empleado import Empleado
from Etapa1.dto.gerente import Gerente

class EmpleadoDAO:
    def __init__(self):
        self.db = ConexionDB()

    def crear(self, empleado):#metodo para crear un empleado
        sql = """
        INSERT INTO empleados (rut, nombre, direccion, telefono, correo, fecha_contrato, salario, id_departamento, rol)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        #obtenemos los valores de forma segura teniendo en cuenta el encapsulamiento
        valores = (
            empleado.get_rut(),
            empleado.get_nombre(),
            empleado.get_direccion(),
            empleado.get_telefono(),
            empleado.get_correo(),
            empleado.get_fecha_contrato(),
            empleado.get_salario(),
            empleado.get_id_departamento(),
            empleado.get_rol()
        )
        
        conexion = self.db.conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute(sql, valores)
                conexion.commit()
                print("Exito: Empleado creado.")
                return True
            except Exception as e:
                if hasattr(e, 'errno') and e.errno == 1062:#1062 es el error que da MySQL cuando se repite un valor en la base de datos
                    print("Error: El RUT o Correo ya existe en la base de datos.")
                else:
                    print(f"Error al crear empleado: {e}")
                return False
            finally:
                cursor.close()
                self.db.cerrar()
        return False

    def leer_todos(self):#metodo para leer todos los empleados
        sql = "SELECT id_empleado, rut, nombre, direccion, telefono, correo, fecha_contrato, salario, id_departamento, rol FROM empleados"
        lista_empleados = []
        
        conexion = self.db.conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute(sql)
                for fila in cursor.fetchall():
                    #!!!!OJOOOO!: convertimos el salario a float porque la BD lo devuelve como decimal!!!!!!
                    salario_float = float(fila[7])
                    rol = fila[9]
                    
                    if rol == 'gerente':
                        emp = Gerente(
                            fila[1],        # rut
                            fila[2],        # nombre
                            fila[3],        # direccion
                            fila[4],        # telefono
                            fila[5],        # correo
                            fila[6],        # fecha
                            salario_float,  # salario corregido
                            fila[0],        # id
                            fila[8]         # id_departamento
                        )
                    else:
                        emp = Empleado(
                            fila[1],        # rut
                            fila[2],        # nombre
                            fila[3],        # direccion
                            fila[4],        # telefono
                            fila[5],        # correo
                            fila[6],        # fecha
                            salario_float,  # salario corregido
                            fila[0],        # id
                            fila[8],        # id_departamento
                            rol             # rol
                        )
                    lista_empleados.append(emp)
            except Exception as e:
                print(f"Error al listar empleados: {e}")
            finally:
                cursor.close()
                self.db.cerrar()
        return lista_empleados

    def actualizar(self, empleado):#metodo para actualizar un empleado
        sql = """
        UPDATE empleados 
        SET rut=%s, nombre=%s, direccion=%s, telefono=%s, correo=%s, salario=%s, id_departamento=%s, rol=%s 
        WHERE id_empleado=%s
        """
        valores = (
            empleado.get_rut(),
            empleado.get_nombre(),
            empleado.get_direccion(),
            empleado.get_telefono(),
            empleado.get_correo(),
            empleado.get_salario(),
            empleado.get_id_departamento(),
            empleado.get_rol(),
            empleado.get_id_empleado()#id va al final de la tupla para que calce con el WHERE
        )
        
        conexion = self.db.conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute(sql, valores)
                conexion.commit()
                if cursor.rowcount > 0:
                    return True
                else:
                    return False
            except Exception as e:
                if hasattr(e, 'errno') and e.errno == 1062:
                    print("Error: El RUT o Correo ya existe en la base de datos.")
                else:
                    print(f"Error al actualizar empleado: {e}")
                return False
            finally:
                cursor.close()
                self.db.cerrar()
        return False

    def eliminar(self, id_empleado):#metodo para eliminar un empleado
        sql = "DELETE FROM empleados WHERE id_empleado = %s"
        
        conexion = self.db.conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute(sql, (id_empleado,))
                conexion.commit()
                return cursor.rowcount > 0
            except Exception as e:
                print(f"Error al eliminar empleado: {e}")
                return False
            finally:
                cursor.close()
                self.db.cerrar()
        return False

    def asignar_a_proyecto(self, id_empleado, id_proyecto):#metodo para asignar un empleado a un proyecto
        sql = "INSERT INTO empleados_proyectos (id_empleado, id_proyecto) VALUES (%s, %s)"
        
        conexion = self.db.conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute(sql, (id_empleado, id_proyecto))
                conexion.commit()
                print("Exito: Asignación completada.")
                return True
            except Exception as e:
                if hasattr(e, 'errno') and e.errno == 1062:#codigo 1062 en MySQL significa "Entrada duplicada", se usa hasattr para verificar si el error tiene el atributo errno y errno para obtener el codigo del error.
                    print("Error: El empleado ya está asignado a ese proyecto.")
                else:
                    print(f"Error al asignar proyecto: {e}")
                return False
            finally:
                cursor.close()
                self.db.cerrar()
        return False