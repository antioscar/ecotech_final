import sys
import os
import stdiomask
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from Etapa2.dto.usuario import Usuario
from Etapa2.dao.usuario import UsuarioDAO
from Etapa2.dao.indicador import IndicadorDAO
from Etapa2.api_mindicador import ClienteAPI

def menu_interno(usuario_logueado):
    cliente_api = ClienteAPI()
    dao_indicador = IndicadorDAO()

    while True:
        print(f"\nBIENVENIDO: {usuario_logueado.get_username().upper()} ({usuario_logueado.get_rol()})")
        print("1. Consultar Indicadores Económicos (API Online)")
        print("2. Ver Historial Guardado (Base de Datos)")
        if usuario_logueado.get_rol().lower() == "admin":
            print("3. Administrar Usuarios")
        print("0. Cerrar Sesión")
        
        opcion = input("Seleccione una opción: ")

        #CONSULTA LOS DATOS DELA API
        if opcion == "1":
            nombre_usuario = usuario_logueado.get_username()
            
            print("\nSELECCIONE INDICADOR:")
            print("1. Unidad de Fomento (UF)")
            print("2. Índice de Valor Promedio (IVP)")
            print("3. Índice de Precio al Consumidor (IPC)")
            print("4. Unidad Tributaria Mensual (UTM)")
            print("5. Dólar Observado")
            print("6. Euro")
            print("7. Todos los indicadores (Valores actuales)")
            print("0. Volver")
            
            op_ind = input("Seleccione: ")
            
            mapa_indicadores = {
                "1": "uf", "2": "ivp", "3": "ipc", 
                "4": "utm", "5": "dolar", "6": "euro"
            }
            
            lista_datos = []
            indicador_seleccionado = None

            if op_ind == "7":
                # Opción para traer todos los indicadores (comportamiento original)
                lista_datos = cliente_api.obtener_indicadores(nombre_usuario)
                indicador_seleccionado = "TODOS"

            elif op_ind in mapa_indicadores:
                indicador_seleccionado = mapa_indicadores[op_ind]
                
                print("\nSELECCIONE TIPO DE CONSULTA:")
                print("1. Últimos valores (30 días)")
                print("2. Fecha específica (dd-mm-yyyy)")
                print("3. Rango de fechas (max 30 días)")
                print("4. Día actual (Hoy)")
                op_fecha = input("Seleccione: ")
                
                if op_fecha == "1":
                    # Por defecto trae los últimos 30 días si no se especifica fecha
                    lista_datos = cliente_api.obtener_datos_indicador(indicador_seleccionado)
                    
                elif op_fecha == "2":
                    fecha_str = input("Ingrese fecha (dd-mm-yyyy): ")
                    lista_datos = cliente_api.obtener_datos_indicador(indicador_seleccionado, fecha=fecha_str)
                    
                elif op_fecha == "3":
                    inicio_str = input("Fecha Inicio (dd-mm-yyyy): ")
                    fin_str = input("Fecha Fin (dd-mm-yyyy): ")
                    
                    try:
                        from datetime import datetime
                        f_inicio = datetime.strptime(inicio_str, "%d-%m-%Y")
                        f_fin = datetime.strptime(fin_str, "%d-%m-%Y")
                        
                        diferencia = (f_fin - f_inicio).days
                        
                        if diferencia < 0:
                            print("Error: La fecha de fin debe ser mayor a la de inicio.")
                        elif diferencia > 30:
                            print("Error: El rango no puede ser mayor a 30 días.")
                        else:
                            # Estrategia: Consultar por año de la fecha de inicio
                            anio_consulta = f_inicio.year
                            todos_datos_anio = cliente_api.obtener_datos_indicador(indicador_seleccionado, año=anio_consulta)
                            
                            # Filtrar localmente
                            lista_datos = []
                            for dato in todos_datos_anio:
                                # La fecha viene como 'yyyy-mm-dd'
                                fecha_dato = datetime.strptime(dato.get_fecha(), "%Y-%m-%d")
                                if f_inicio <= fecha_dato <= f_fin:
                                    lista_datos.append(dato)
                                    
                    except ValueError:
                        print("Error: Formato de fecha incorrecto.")
                
                elif op_fecha == "4":
                    from datetime import datetime
                    fecha_hoy = datetime.now().strftime("%d-%m-%Y")
                    print(f"Consultando por fecha de hoy: {fecha_hoy}")
                    lista_datos = cliente_api.obtener_datos_indicador(indicador_seleccionado, fecha=fecha_hoy)

            elif op_ind == "0":
                pass
            else:
                print("Opción de indicador no válida.")
            
            if lista_datos:
                titulo = indicador_seleccionado.upper() if isinstance(indicador_seleccionado, str) else "RESULTADOS"
                print(f"\nVALORES OBTENIDOS ({titulo})")
                for i, indicador in enumerate(lista_datos):
                    print(f"{i+1}. {indicador.mostrar_datos()}")
                
                guardar = input("\n¿Desea guardar estos datos en la base de datos? (s/n): ")
                if guardar.lower() == 's':
                    contador = 0
                    for indicador in lista_datos:
                        if dao_indicador.guardar_indicador(indicador):
                            contador += 1
                    print(f"Se guardaron {contador} registros correctamente.")
            elif op_ind != "0" and indicador_seleccionado:
                 print("No se encontraron datos para los criterios seleccionados.")

        elif opcion == "2":#AQUI SE VE EL HISTORIAL DE LAS CONSULTAS EN LA BD
            print("\nHISTORIAL DE CONSULTAS")
            historial = dao_indicador.leer_historial()
            if not historial:
                print("No hay historial disponible.")
            for h in historial:
                print(f"[Fecha Valor: {h.get_fecha()}] {h.get_nombre()}: ${h.get_valor()}")

        elif opcion == "3" and usuario_logueado.get_rol().lower() == "admin":
            dao_usuario = UsuarioDAO()
            while True:
                print("\nADMINISTRACIÓN DE USUARIOS")
                usuarios = dao_usuario.listar_usuarios()
                for u in usuarios:
                    print(f"ID: {u.get_id_usuario()} | User: {u.get_username()} | Rol: {u.get_rol()}")
                
                print("\nOpciones:")
                print("1. Eliminar Usuario")
                print("2. Actualizar Usuario")
                print("0. Volver")
                
                sub_opcion = input("Seleccione: ")
                
                if sub_opcion == "1":
                    id_eliminar = input("ID del usuario a eliminar: ")
                    if dao_usuario.eliminar_usuario(id_eliminar):
                        print("Usuario eliminado.")
                    else:
                        print("Error al eliminar.")
                
                elif sub_opcion == "2":
                    id_actualizar = input("ID del usuario a actualizar: ")
                    # Buscar usuario por ID (simplificado, reusamos lista)
                    usuario_a_editar = next((u for u in usuarios if str(u.get_id_usuario()) == id_actualizar), None)
                    
                    if usuario_a_editar:
                        nuevo_user = input(f"Nuevo username ({usuario_a_editar.get_username()}): ") or usuario_a_editar.get_username()
                        nuevo_rol = input(f"Nuevo rol ({usuario_a_editar.get_rol()}): ") or usuario_a_editar.get_rol()
                        nueva_pass = input("Nueva contraseña (dejar vacio para no cambiar): ")
                        
                        usuario_a_editar.set_username(nuevo_user)
                        usuario_a_editar.set_rol(nuevo_rol)
                        
                        if dao_usuario.actualizar_usuario(usuario_a_editar, nueva_pass if nueva_pass else None):
                            print("Usuario actualizado.")
                        else:
                            print("Error al actualizar.")
                    else:
                        print("Usuario no encontrado.")
                        
                elif sub_opcion == "0":
                    break

        elif opcion == "0":
            print("Cerrando sesión...")
            break
        else:
            print("Opción no válida.")

def inicio_sesion():
    dao_usuario = UsuarioDAO()
    while True:
        print("\n" + "="*45)
        print("LOGIN CONSULTA INDICADORES ECONÓMICOS ECOTECH")
        print("="*45)
        print("1. Iniciar Sesión")
        print("2. Registrar Nuevo Usuario")
        print("0. Salir")
        opcion = input("Opción: ")
        if opcion == "1":
            user = input("Usuario: ")
            password = stdiomask.getpass(prompt='Contraseña: ', mask='*')#usamos stdiomask para la máscara de password
            usuario_valido = dao_usuario.login(user, password)
            if usuario_valido:
                menu_interno(usuario_valido)
            
        #REGISTRO
        elif opcion == "2":
            print("\nCREAR CUENTA")
            u = input("Ingrese nuevo usuario: ")
            p = stdiomask.getpass(prompt='Ingrese nueva contraseña: ', mask='*')
            
            nuevo_usuario = Usuario(u, p, "empleado")
            dao_usuario.registrar(nuevo_usuario, p)
            
        elif opcion == "0":
            print("Saliendo del sistema...")
            sys.exit()
        else:
            print("Opción incorrecta.")

if __name__ == "__main__":
    inicio_sesion()