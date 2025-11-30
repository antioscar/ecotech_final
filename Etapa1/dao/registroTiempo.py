import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))

from Database.conexion import ConexionDB
from Etapa1.dto.registroTiempo import RegistroTiempo

class RegistroTiempoDAO:
    def __init__(self):
        self.db = ConexionDB()


    def registrar_horas(self, registro):#metodo para registrar horas
        sql = """
        INSERT INTO registro_tiempo (fecha, horas, descripcion, id_empleado, id_proyecto)
        VALUES (%s, %s, %s, %s, %s)
        """
        valores = (
            registro.get_fecha(), 
            registro.get_horas(), 
            registro.get_descripcion(), 
            registro.get_id_empleado(), 
            registro.get_id_proyecto()
        )
        
        conexion = self.db.conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute(sql, valores)
                conexion.commit()
                print("Horas registradas exitosamente.")
                return True
            except Exception as e:
                print(f"Error al registrar horas: {e}")
                return False
            finally:
                cursor.close()
                self.db.cerrar()
        return False

    def leer_todos(self):#metodo para leer todos los registros
        sql = "SELECT id_registro, fecha, horas, descripcion, id_empleado, id_proyecto FROM registro_tiempo"
        lista = []
        
        conexion = self.db.conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute(sql)
                for fila in cursor.fetchall():
                    reg = RegistroTiempo(fila[1], fila[2], fila[3], fila[4], fila[5], fila[0])#aqui instanciamos el objeto registroTiempo con los datos de la base
                    lista.append(reg)
            except Exception as e:
                print(f"Error al leer registros: {e}")
            finally:
                cursor.close()
                self.db.cerrar()
        return lista

    def actualizar(self, registro):#metodo para actualizar un registro
        sql = "UPDATE registro_tiempo SET fecha=%s, horas=%s, descripcion=%s WHERE id_registro=%s"
        valores = (
            registro.get_fecha(), 
            registro.get_horas(), 
            registro.get_descripcion(), 
            registro.get_id_registro()
        )
        
        conexion = self.db.conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute(sql, valores)
                conexion.commit()
                return cursor.rowcount > 0#rowcount es el numero de filas afectadas
            except Exception as e:
                print(f"Error al actualizar registro: {e}")
                return False
            finally:
                cursor.close()
                self.db.cerrar()
        return False

    def eliminar(self, id_registro):#metodo para eliminar un registro
        sql = "DELETE FROM registro_tiempo WHERE id_registro = %s"
        
        conexion = self.db.conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute(sql, (id_registro,))
                conexion.commit()
                return cursor.rowcount > 0
            except Exception as e:
                print(f"Error al eliminar registro: {e}")
                return False
            finally:
                cursor.close()
                self.db.cerrar()
        return False