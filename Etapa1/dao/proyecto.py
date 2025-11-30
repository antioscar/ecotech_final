import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from Database.conexion import ConexionDB
from Etapa1.dto.proyecto import Proyecto

class ProyectoDAO:
    def __init__(self):
        self.db = ConexionDB()

    def crear(self, proyecto):#metodo para crear un proyecto
        sql = "INSERT INTO proyectos (nombre, descripcion, fecha_inicio) VALUES (%s, %s, %s)"
        valores = (proyecto.get_nombre(), proyecto.get_descripcion(), proyecto.get_fecha_inicio())
        
        conexion = self.db.conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute(sql, valores)
                conexion.commit()
                print("Exito: Proyecto registrado.")
                return True
            except Exception as e:
                print(f"Error al crear proyecto: {e}")
                return False
            finally:
                cursor.close()
                self.db.cerrar()
        return False

    def leer_todos(self):#metodo para leer todos los proyectos
        sql = "SELECT id_proyecto, nombre, descripcion, fecha_inicio FROM proyectos"
        lista_proyectos = []
        
        conexion = self.db.conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute(sql)
                datos = cursor.fetchall()
                
                for fila in datos:
                    # fila: id(0), nombre(1), descripcion(2), fecha(3)
                    proy = Proyecto(fila[1], fila[2], fila[3], fila[0])
                    
                    # Obtener empleados asignados
                    sql_empleados = """
                        SELECT e.id_empleado, e.nombre 
                        FROM empleados e
                        JOIN empleados_proyectos ep ON e.id_empleado = ep.id_empleado
                        WHERE ep.id_proyecto = %s
                    """
                    cursor.execute(sql_empleados, (proy.get_id_proyecto(),))
                    empleados_data = cursor.fetchall()
                    
                    # Guardamos una lista de diccionarios o tuplas con la info básica
                    lista_empleados = [{'id': e[0], 'nombre': e[1]} for e in empleados_data]
                    proy.set_empleados_asignados(lista_empleados)
                    
                    lista_proyectos.append(proy)
            except Exception as e:
                print(f"Error al leer proyectos: {e}")
            finally:
                cursor.close()
                self.db.cerrar()
        return lista_proyectos

    def actualizar(self, proyecto):#metodo para actualizar un proyecto
        sql = "UPDATE proyectos SET nombre=%s, descripcion=%s, fecha_inicio=%s WHERE id_proyecto=%s"
        valores = (
            proyecto.get_nombre(), 
            proyecto.get_descripcion(), 
            proyecto.get_fecha_inicio(), 
            proyecto.get_id_proyecto()
        )
        
        conexion = self.db.conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute(sql, valores)
                conexion.commit()
                return cursor.rowcount > 0
            except Exception as e:
                print(f"Error al actualizar proyecto: {e}")
                return False
            finally:
                cursor.close()
                self.db.cerrar()
        return False

    def eliminar(self, id_proyecto):#metodo para eliminar un proyecto
        sql = "DELETE FROM proyectos WHERE id_proyecto = %s"
        
        conexion = self.db.conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute(sql, (id_proyecto,))
                conexion.commit()
                return cursor.rowcount > 0
            except Exception as e:
                print(f"Error al eliminar proyecto: {e}")
                return False
            finally:
                cursor.close()
                self.db.cerrar()
        return False