import pyautogui
import time
import keyboard
#import random 

#guardo las cordenadas
#fila1_x = 2154
#fial2_x = 2251
#fila3_x = 2352
#fila4_x = 2445
#destino_y = 1505

#--- EL TRUCO DE VELOCIDAD---
#esto quita el freno de mano automatico de PyAutoGUI
pyautogui.PAUSE = 0

#mis cordenadas
filas_x = [2154, 2251, 2352, 2445]
destino_y = 1475

def clicl_humano(x, y):
    pyautogui.mouseDown(x, y)#presiona el clic izquierdo y lo mantiene
    time.sleep(0.01)#espera 10 milisegundos (como un dedo real)
    pyautogui.mouseUp(x, y)#suelta el clic


print("en bot arranca 3 o 2 segundos despues para poder darle play")
time.sleep(3) #esta pausa da tiempo a apretar START

print("Bot iniciado... presione 'q' para salir")

#creo el bucle principal
while keyboard.is_pressed('q') == False:

    #revisamos cada una de las filas
    for x in filas_x:
        #extraemos los 3 colores del pixel: ROJO (r), VERDE(g) y AZUL(b)
        r, g, b = pyautogui.pixel(x, destino_y)


        #verificamos que el color sea muy oscuro (cercano al 0,0,0)
        if r < 10 and g < 10 and b < 10:
            clicl_humano(x, destino_y)#usamos nuestra nueva funcion
            
            break #el 'break' hace que deje de revisar esta linea y vuelva al principio del while

'''
para empezar a usar abrir la terminal y escribir 'sudo python3 Bot.py', y si queres cambiar el rango de las cordenadas
metete a la terminal y escribi 'python3' cuando estes adentro (aparecen los '>>>') y ahi escribis estas dos lineas
import pyautogui
pyautogui.displayMousePosition()

vas a ver numeros x, y, esas son tus cordenadas 
'''            



