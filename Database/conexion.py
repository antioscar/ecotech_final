import mysql.connector
from mysql.connector import Error

class ConexionDB:
    def __init__(self):
        self.__host = "localhost"
        self.__user = "root"
        self.__password = ""
        self.__database = "ecotech_db"
        self.conexion = None

    def conectar(self):#Establece la conexión con la base de datos.
        try:
            self.conexion = mysql.connector.connect(
                host=self.__host,
                user=self.__user,
                password=self.__password,
                database=self.__database
            )
            if self.conexion.is_connected():
                return self.conexion
        except Error as e:
            print(f"Error al conectar a la base de datos: {e}")
            return None

    def cerrar(self):#Cierra la conexión activa si existe.
        if self.conexion and self.conexion.is_connected():
            self.conexion.close()
