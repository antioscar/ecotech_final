import requests
from datetime import datetime # Para registrar la fecha de consulta
from Etapa2.dto.indicador import Indicador

class ClienteAPI:
    def __init__(self):
        self.url_base = "https://mindicador.cl/api"

    def obtener_indicadores(self, nombre_usuario):
        fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("\n" + "*"*50)
        print("REGISTRO DE AUDITORÍA - CONSUMO API")
        print("*"*50)
        print(f"USUARIO CONSULTOR: {nombre_usuario}")
        print(f"FECHA CONSULTA:    {fecha_actual}")
        print(f"SOLICITUD:         Obtener últimos indicadores (UF, Dolar, etc)")
        print(f"ESTADO:            Conectando a mindicador.cl...")
        
        try:
            respuesta = requests.get(self.url_base)
            if respuesta.status_code == 200:
                print(f"RESPUESTA API: Éxito (Código 200)")
                print("*"*50 + "\n")
                datos_json = respuesta.json()#AQUI HACE LA DESERIALIZACIÓN
                
                lista_indicadores = []
                
                #UF
                if 'uf' in datos_json:
                    data_uf = datos_json['uf']## data_uf['fecha'][:10] es la fecha del dato respecto a la API
                    ind_uf = Indicador("UF", data_uf['valor'], data_uf['fecha'][:10])
                    lista_indicadores.append(ind_uf)

                #Dolar
                if 'dolar' in datos_json:
                    data_dolar = datos_json['dolar']
                    ind_dolar = Indicador("Dolar", data_dolar['valor'], data_dolar['fecha'][:10])
                    lista_indicadores.append(ind_dolar)

                #Euro
                if 'euro' in datos_json:
                    data_euro = datos_json['euro']
                    ind_euro = Indicador("Euro", data_euro['valor'], data_euro['fecha'][:10])
                    lista_indicadores.append(ind_euro)
                    
                #UTM
                if 'utm' in datos_json:
                    data_utm = datos_json['utm']
                    ind_utm = Indicador("UTM", data_utm['valor'], data_utm['fecha'][:10])
                    lista_indicadores.append(ind_utm)
                    
                return lista_indicadores
            else:
                print(f"Error al obtener indicadores: Código {respuesta.status_code}")
                return []
        except Exception as e:
            print(f"Error de conexión: {e}")
            return []

    def obtener_datos_indicador(self, indicador, fecha=None, año=None):
        # indicador: 'uf', 'ivp', 'ipc', 'utm', 'dolar', 'euro'
        # fecha: 'dd-mm-yyyy' (para un día específico)
        # año: 'yyyy' (para obtener todo el año y filtrar después)
        
        es_mensual = indicador.lower() in ['ipc', 'utm']
        url = f"{self.url_base}/{indicador}"
        
        dt_fecha_pedida = None
        
        if fecha:
            if es_mensual:
                # Para indicadores mensuales, si piden un día específico, consultamos el año
                # y luego filtramos por el mes correspondiente.
                try:
                    dt_fecha_pedida = datetime.strptime(fecha, "%d-%m-%Y")
                    url += f"/{dt_fecha_pedida.year}"
                except ValueError:
                    print("Error: Formato de fecha incorrecto.")
                    return []
            else:
                url += f"/{fecha}"
        elif año:
            url += f"/{año}"
            
        print(f"CONSULTANDO: {url}")
        
import requests
from datetime import datetime # Para registrar la fecha de consulta
from Etapa2.dto.indicador import Indicador

class ClienteAPI:
    def __init__(self):
        self.url_base = "https://mindicador.cl/api"

    def obtener_indicadores(self, nombre_usuario):
        fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("\n" + "*"*50)
        print("REGISTRO DE AUDITORÍA - CONSUMO API")
        print("*"*50)
        print(f"USUARIO CONSULTOR: {nombre_usuario}")
        print(f"FECHA CONSULTA:    {fecha_actual}")
        print(f"SOLICITUD:         Obtener últimos indicadores (UF, Dolar, etc)")
        print(f"ESTADO:            Conectando a mindicador.cl...")
        
        try:
            respuesta = requests.get(self.url_base)
            if respuesta.status_code == 200:
                print(f"RESPUESTA API: Éxito (Código 200)")
                print("*"*50 + "\n")
                datos_json = respuesta.json()#AQUI HACE LA DESERIALIZACIÓN
                
                lista_indicadores = []
                
                #UF
                if 'uf' in datos_json:
                    data_uf = datos_json['uf']## data_uf['fecha'][:10] es la fecha del dato respecto a la API
                    ind_uf = Indicador("UF", data_uf['valor'], data_uf['fecha'][:10])
                    lista_indicadores.append(ind_uf)

                #Dolar
                if 'dolar' in datos_json:
                    data_dolar = datos_json['dolar']
                    ind_dolar = Indicador("Dolar", data_dolar['valor'], data_dolar['fecha'][:10])
                    lista_indicadores.append(ind_dolar)

                #Euro
                if 'euro' in datos_json:
                    data_euro = datos_json['euro']
                    ind_euro = Indicador("Euro", data_euro['valor'], data_euro['fecha'][:10])
                    lista_indicadores.append(ind_euro)
                    
                #UTM
                if 'utm' in datos_json:
                    data_utm = datos_json['utm']
                    ind_utm = Indicador("UTM", data_utm['valor'], data_utm['fecha'][:10])
                    lista_indicadores.append(ind_utm)
                    
                return lista_indicadores
            else:
                print(f"Error al obtener indicadores: Código {respuesta.status_code}")
                return []
        except Exception as e:
            print(f"Error de conexión: {e}")
            return []

    def obtener_datos_indicador(self, indicador, fecha=None, año=None):
        # indicador: 'uf', 'ivp', 'ipc', 'utm', 'dolar', 'euro'
        # fecha: 'dd-mm-yyyy' (para un día específico)
        # año: 'yyyy' (para obtener todo el año y filtrar después)
        
        es_mensual = indicador.lower() in ['ipc', 'utm']
        url = f"{self.url_base}/{indicador}"
        
        dt_fecha_pedida = None
        
        if fecha:
            if es_mensual:
                # Para indicadores mensuales, si piden un día específico, consultamos el año
                # y luego filtramos por el mes correspondiente.
                try:
                    dt_fecha_pedida = datetime.strptime(fecha, "%d-%m-%Y")
                    url += f"/{dt_fecha_pedida.year}"
                except ValueError:
                    print("Error: Formato de fecha incorrecto.")
                    return []
            else:
                url += f"/{fecha}"
        elif año:
            url += f"/{año}"
            
        print(f"CONSULTANDO: {url}")
        
        try:
            respuesta = requests.get(url)
            if respuesta.status_code == 200:#Si la respuesta es exitosa (Código 200)
                datos_json = respuesta.json()
                lista_indicadores = []
                
                if 'serie' in datos_json:
                    # Intentar buscar coincidencia exacta primero
                    for item in datos_json['serie']:
                        # item['fecha'] viene como "YYYY-MM-DDTHH:MM:SS.sssZ"
                        fecha_item_str = item['fecha'][:10]
                        
                        if fecha and es_mensual and dt_fecha_pedida:
                            # Filtrado manual para IPC/UTM: coincidir mes y año
                            dt_item = datetime.strptime(fecha_item_str, "%Y-%m-%d")
                            if dt_item.month == dt_fecha_pedida.month and dt_item.year == dt_fecha_pedida.year:
                                ind = Indicador(indicador.upper(), item['valor'], fecha_item_str)
                                lista_indicadores.append(ind)
                        else:
                            # Caso normal (diario o rango anual completo)
                            ind = Indicador(indicador.upper(), item['valor'], fecha_item_str)
                            lista_indicadores.append(ind)
                    
                    # Si es mensual, se pidió fecha específica, y no se encontró (ej: mes actual no publicado),
                    # devolvemos el último disponible del año.
                    if fecha and es_mensual and not lista_indicadores and datos_json['serie']:
                        ultimo_item = datos_json['serie'][0]
                        ind = Indicador(indicador.upper(), ultimo_item['valor'], ultimo_item['fecha'][:10])
                        lista_indicadores.append(ind)
                
                return lista_indicadores
            else:
                print(f"Error al consultar {indicador}: Código {respuesta.status_code}")
                return []
        except Exception as e:
            print(f"Error de conexión: {e}")
            return []