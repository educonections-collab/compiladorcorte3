#CODIGO ARENA 
#Definir los parámetros del sistema:
#Frecuencia de despacho de autobuses (actualmente cada 20 minutos).
#Tiempo de abordaje por persona (10 segundos).
#Capacidad del autobús (40 pasajeros).
#Tiempo de descanso del conductor en el parqueadero (10 minutos).
#Porcentaje de pasajeros que se quedan en el siguiente municipio (40%) o en el siguiente siguiente (60%).

import simpy

import random

import matplotlib.pyplot as plt



# Parámetros del sistema

tiempo_abordaje = 10  # segundos por persona

capacidad_autobus = 40

tiempo_descanso_conductor = 10  # minutos

porcentaje_siguiente_municipio = 0.4



# Variables para animación

tiempos_bus = []  # Lista para almacenar los tiempos de llegada de los autobuses

pasajeros_abordados = []  # Lista para almacenar la cantidad de pasajeros abordados



# Función para el proceso de autobús

def autobus(env, nombre, ruta, tiempo_entre_buses, capacidad_autobus):

    while True:

        # Tiempo de viaje

        yield env.timeout(tiempo_entre_buses)

        

        tiempos_bus.append(env.now)  # Registrar tiempo de llegada del autobús

        

        # Tiempo de transporte

        yield env.timeout(tiempo_entre_paradas[ruta])

        

        # Descanso del conductor al final de la ruta

        if ruta == 'M3':

            yield env.timeout(tiempo_descanso_conductor)



# Función para el proceso de pasajeros

def llegada_pasajeros(env, ruta):

    while True:

        # Simular llegada de pasajeros con distribución de Poisson

        tiempo_llegada_pasajero = random.expovariate(tasas_llegada_pasajeros[ruta])

        yield env.timeout(tiempo_llegada_pasajero)

        

        # Cantidad de pasajeros que abordan

        pasajeros_abordan = random.randint(1, capacidad_autobus)

        # Distribución de destino de pasajeros

        destino_siguiente = 'M2' if random.random() < porcentaje_siguiente_municipio else 'M3'

        

        pasajeros_abordados.append(pasajeros_abordan)  # Registrar cantidad de pasajeros abordados



# Configuración de la simulación

env = simpy.Environment()



# Definición de tiempos de transporte entre municipios y tasas de llegada de pasajeros

tiempo_entre_paradas = {'P_M1': random.uniform(3, 7), 'M1_M2': random.expovariate(1/25),

                        'M2_M3': random.expovariate(1/38), 'M3_P': random.expovariate(1/21)}

tasas_llegada_pasajeros = {'M1': 22, 'M2': 31, 'M3': 27}



# Crear procesos de autobuses

for i in range(3):

    env.process(autobus(env, f'{i+1}', 'P_M1', 20, capacidad_autobus))



# Crear procesos de llegada de pasajeros

for ruta in ['M1', 'M2', 'M3']:

    env.process(llegada_pasajeros(env, ruta))



# Ejecutar la simulación

env.run(until=8*60)  # 8 horas de simulación (de 6 am a 2 pm)



# Gráfico de animación

plt.figure(figsize=(10, 6))

plt.plot(tiempos_bus, pasajeros_abordados, marker='o', linestyle='', markersize=8, label='Autobús')

plt.xlabel('Tiempo')

plt.ylabel('Pasajeros Abordados')

plt.title('Simulación del Sistema de Transporte')

plt.legend()

plt.grid(True)

plt.show()
