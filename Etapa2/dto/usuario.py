class Usuario:
    def __init__(self, username, password, rol="empleado", id_usuario=None):
        self.__id_usuario = id_usuario
        self.__username = username
        self.__password = password #OJOOOO! guardamos el hash, no la clave real 
        self.__rol = rol

    def get_id_usuario(self):
        return self.__id_usuario
    
    def set_id_usuario(self, id_usuario):
        self.__id_usuario = id_usuario

    def get_username(self):
        return self.__username

    def set_username(self, username):
        self.__username = username

    def get_password(self):
        return self.__password

    def set_password(self, password):
        self.__password = password

    def get_rol(self):
        return self.__rol

    def set_rol(self, rol):
        self.__rol = rol