import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from Database.conexion import ConexionDB
from Etapa1.dto.departamento import Departamento

class DepartamentoDAO:
    def __init__(self):
        self.db = ConexionDB()

    def crear(self, depto):#metodo para crear un departamento
        sql = "INSERT INTO departamentos (nombre, id_gerente) VALUES (%s, %s)"#usamos %s para evitar ataques de inyección SQL (Seguridad)
        valores = (depto.get_nombre(), depto.get_id_gerente())#obtenemos los datos del objeto usando los métodos get
        
        conexion = self.db.conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute(sql, valores)
                conexion.commit() # Guardamos los cambios permanentemente
                print("Departamento creado exitosamente.")
                return True
            except Exception as e:
                print(f"Error al crear departamento: {e}")
                return False
            finally:
                cursor.close()
                self.db.cerrar()
        return False

    def listar_todos(self):#metodo para leer todos los departamentos
        sql = """
            SELECT d.id_departamento, d.nombre, d.id_gerente, e.nombre 
            FROM departamentos d
            LEFT JOIN empleados e ON d.id_gerente = e.id_empleado
        """
        lista_resultados = []
        
        conexion = self.db.conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute(sql)
                datos = cursor.fetchall() # Traemos todas las filas
                
                for fila in datos:
                    # fila[0]=id_depto, fila[1]=nombre_depto, fila[2]=id_gerente, fila[3]=nombre_gerente
                    obj_depto = Departamento(fila[1], fila[2], fila[0], fila[3])
                    lista_resultados.append(obj_depto)
                    
            except Exception as e:
                print(f"Error al listar departamentos: {e}")
            finally:
                cursor.close()
                self.db.cerrar()
        
        return lista_resultados

    def actualizar(self, depto):#metodo para actualizar un departamento
        sql = "UPDATE departamentos SET nombre=%s, id_gerente=%s WHERE id_departamento=%s"
        valores = (depto.get_nombre(), depto.get_id_gerente(), depto.get_id_departamento())
        
        conexion = self.db.conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute(sql, valores)
                conexion.commit()
                if cursor.rowcount > 0:#rowcount se usa para saber cuantas filas se actualizaron
                    return True
                else:
                    return False
            except Exception as e:
                print(f"Error al actualizar: {e}")
                return False
            finally:
                cursor.close()
                self.db.cerrar()
        return False

    def eliminar(self, id_depto):#metodo para eliminar un departamento
        sql = "DELETE FROM departamentos WHERE id_departamento = %s"
        
        conexion = self.db.conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute(sql, (id_depto,)) # Pasamos el id como tupla
                conexion.commit()
                return cursor.rowcount > 0
            except Exception as e:
                print(f"Error al eliminar: {e}")
                return False
            finally:
                cursor.close()
                self.db.cerrar()
        return False