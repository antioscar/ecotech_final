import sys
import os
import bcrypt 
from Database.conexion import ConexionDB
from Etapa2.dto.usuario import Usuario

class UsuarioDAO:#este será el login de usuario 
    def __init__(self):
        self.db = ConexionDB()

    def registrar(self, usuario, password_plana):
        bytes_password = password_plana.encode('utf-8')#convierte la contrsaeña en bytes
        sal = bcrypt.gensalt()
        password_hasheada = bcrypt.hashpw(bytes_password, sal)#HASHEA LA PASSWORD
        sql = "INSERT INTO usuarios (username, password_hash, rol) VALUES (%s, %s, %s)"#SE GUARDA EL HASH, NO LA CLAVE!
        valores = (usuario.get_username(), password_hasheada, usuario.get_rol())
        
        conexion = self.db.conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute(sql, valores)
                conexion.commit()
                print(">> Éxito: Usuario registrado de forma segura.")
                return True
            except Exception as e:
                print(f"Error al registrar usuario: {e}")
            finally:
                cursor.close()
                self.db.cerrar()
        return False

    def login(self, username, password_plana):

        sql = "SELECT id_usuario, username, password_hash, rol FROM usuarios WHERE username = %s"#compara la contraseña con el hash guardado
        conexion = self.db.conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute(sql, (username,))
                resultado = cursor.fetchone()
                
                if resultado:
                    hash_guardado = resultado[2].encode('utf-8') # El hash de la BD
                    
                    pass_ingresada = password_plana.encode('utf-8') # La que escribió el usuario
                    if bcrypt.checkpw(pass_ingresada, hash_guardado):#verifica si coinciden
                        return Usuario(resultado[1], resultado[2], resultado[3], resultado[0])
                
                print("Error. Usuario o contraseña incorrectos.")
                return None
                
            except Exception as e:
                print(f"Error en login: {e}")
            finally:
                cursor.close()
                self.db.cerrar()
        return None

    def listar_usuarios(self):
        sql = "SELECT id_usuario, username, rol FROM usuarios"
        conexion = self.db.conectar()
        usuarios = []
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute(sql)
                resultados = cursor.fetchall()
                for fila in resultados:
                    # No devolvemos el password hash por seguridad
                    usuarios.append(Usuario(fila[1], "", fila[2], fila[0]))
            except Exception as e:
                print(f"Error al listar usuarios: {e}")
            finally:
                cursor.close()
                self.db.cerrar()
        return usuarios

    def eliminar_usuario(self, id_usuario):
        sql = "DELETE FROM usuarios WHERE id_usuario = %s"
        conexion = self.db.conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                cursor.execute(sql, (id_usuario,))
                conexion.commit()
                return True
            except Exception as e:
                print(f"Error al eliminar usuario: {e}")
            finally:
                cursor.close()
                self.db.cerrar()
        return False

    def actualizar_usuario(self, usuario, nueva_password=None):
        conexion = self.db.conectar()
        if conexion:
            try:
                cursor = conexion.cursor()
                if nueva_password:
                    bytes_password = nueva_password.encode('utf-8')
                    sal = bcrypt.gensalt()
                    password_hasheada = bcrypt.hashpw(bytes_password, sal)
                    sql = "UPDATE usuarios SET username=%s, rol=%s, password_hash=%s WHERE id_usuario=%s"
                    valores = (usuario.get_username(), usuario.get_rol(), password_hasheada, usuario.get_id_usuario())
                else:
                    sql = "UPDATE usuarios SET username=%s, rol=%s WHERE id_usuario=%s"
                    valores = (usuario.get_username(), usuario.get_rol(), usuario.get_id_usuario())
                
                cursor.execute(sql, valores)
                conexion.commit()
                return True
            except Exception as e:
                print(f"Error al actualizar usuario: {e}")
            finally:
                cursor.close()
                self.db.cerrar()
        return False