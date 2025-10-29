# Limpieza consola
import time
import os

if os.name == 'nt':
    os.system('cls')
else:
    os.system('clear')

def calcula_media(diccionario):
    return sum(diccionario.values())/len(diccionario)

alumnos = {"Ana":8.5,
           "Luis":7.0,
           "Clara":9.2}



print('Listado de alumnos y notas')
for nombre, nota in alumnos.items():
    print(f' {nombre}: {nota}')

print(f'\n Nota media del grupo: {calcula_media(alumnos):.2f}')
