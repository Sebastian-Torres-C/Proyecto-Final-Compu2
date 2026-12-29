#Importar libreria
import numpy as np

#Fucnion de prueba

def sumar(numero1,numero2):
    suma = numero1+numero2
    return suma

#Función de suavizado con la misma metodologia que Hathaway (2015), The Solar Cycle: https://pmc.ncbi.nlm.nih.gov/articles/PMC4841188/ 

#Cada mes se reemplaza por el promedio de 13 meses (6 antes, el propio mes y 6 despues).
#Asi se reduce el ruido y se suavizan los saltos entre cada mes

#La fucnion recibe un array de NumPy con las manchas de cada mes

def suavizar(manchas):

    # Segun la metodologia planteado el primer y el ultimo mes pesan 0.5 y los 11 del centro pesan 1 (esto con el objetivo de 
    #considerar 12 meses para el suavizado de cada dato.
    #En otras palabras se puede ver de esta forma 0.5 + 11 + 0.5 = 12, es decir, un año completo centrado en el mes.
    pesos = np.array([0.5, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0.5])

    #Se crea el array vacio para ingresar los valores resultantes
    suave = np.full(len(manchas), np.nan)

    #Se recorre la data mes por mes (se ignoran los 6 primeros y ultimos meses, debido a que no se les puede sacar el promedio).
    for i in range(6, len(manchas) - 6):

        #Se toman los 13 meses centrados en la variable i.
        trece_meses = manchas[i - 6:i + 7]

        #Se multiplica cada mes por su peso, se suma todo y se divide en 12, para posteriormente ser guardado en el array vacio del resultado
        suave[i] = np.sum(pesos * trece_meses) / np.sum(pesos)
    return suave

#Funcion que busca los minimos de la data suavizada, es decir, donde termina un ciclo y comienza el siguiente

#un mes es un minimo si tiene el valor mas bajo entre los 5 años anteriores y los 5 siguientes (60 meses por lado)
def buscar_minimos(suavizado, rango_meses=60):

    #Lista con la posicion de cada minimo, y otra para los meses seguidos que comparan al valor mas bajo
    minimos = []
    empates = []

    #Se recorre la data dejando espacio en los bordes para la ventana y los 6 meses sin valor del suavizado
    for i in range(6 + rango_meses, len(suavizado) - 6 - rango_meses):

        #Se toman los meses que rodean al mes i para un array
        tramo = suavizado[i - rango_meses:i + rango_meses + 1]

        #Si el mes i es el mas bajo del tramo se guarda como candidato
        if suavizado[i] == np.min(tramo):
            empates.append(i)

        #Cuando se acaban los candidatos seguidos se elige el del centro.
        elif len(empates) > 0:
            minimos.append(empates[len(empates) // 2])
            empates = []
    return minimos

#Transformada de Fourier para el analisis de los ciclos solares

#Fourier separa la data en ondas de distintos periodos, la de mayor potencia es la que mas pesa
def fourier(manchas):

    #Se resta el promedio para estudiar solo las subidas y bajadas
    variacion = manchas - np.mean(manchas)

    #Potencia nos indica cuanto pesa cada onda
    potencia = np.abs(np.fft.rfft(variacion))**2

    #Frecuencia de cada onda en ciclos por año (hay un dato cada 1/12 de año)
    frecuencia = np.fft.rfftfreq(len(manchas), d=1/12)

    #El periodo es 1/frecuencia, se ignora la primera ya que es 0 y no se puede dividir por ella
    periodo = 1 / frecuencia[1:]

    #Se divide por el maximo para que la onda mas fuerte valga 1
    potencia = potencia[1:] / np.max(potencia[1:])
    return periodo, potencia