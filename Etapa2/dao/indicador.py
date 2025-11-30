import sys
import os
from Database.conexion import ConexionDB
from Etapa2.dto.indicador import Indicador

class IndicadorDAO:#clase que maneja la persistencia de los indicadores en la base de datos
    def __init__(self):
        self.db = ConexionDB()

    def guardar_indicador(self, indicador):
        sql = """
        INSERT INTO indicadores_economicos (nombre_indicador, valor, fecha_valor, origen) 
        VALUES (%s, %s, %s, %s)
        """
        valores = (
            indicador.get_nombre(), 
            indicador.get_valor(), 
            indicador.get_fecha(), 
            indicador.get_origen()
        )
        
        conexion = self.db.conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute(sql, valores)
                conexion.commit()
                return True
            except Exception as e:
                print(f"Error al guardar indicador: {e}")
            finally:
                cursor.close()
                self.db.cerrar()
        return False
        
    def leer_historial(self):#lee todos los indicadores de la base de datos
        sql = "SELECT * FROM indicadores_economicos ORDER BY fecha_consulta DESC"
        lista = []
        
        conexion = self.db.conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute(sql)
                for fila in cursor.fetchall():
                    ind = Indicador(fila[1], float(fila[2]), fila[3], fila[5], fila[0])
                    lista.append(ind)
            except Exception as e:
                print(f"Error al leer historial: {e}")
            finally:
                cursor.close()
                self.db.cerrar()
        return lista