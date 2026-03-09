import os
import time
import tkinter as tk
from tkinter import Button, ttk, Frame, Label, Entry
class Cronometro():
    def __init__(self):
        self.ventanaCrono = tk.Tk()
        self.ventanaCrono.title('Cronometro')
        self.ventanaCrono.geometry('250x160')
        self.ventanaCrono.resizable(False,False)
        self.ventanaCrono.config(bg='white')
        self.ventanaCrono.iconbitmap("icono.ico")
        self.agregar()
        self.ventanaCrono.mainloop()
    def agregar(self):
        self.btnStart = Button(text='Start',bg='cyan',command=self.crono_inicio) # ,command=self.crono_inicio
        self.btnStart.place(x=25,y=130)
        miFrame = Frame(self.ventanaCrono, width=250, height=120)
        miFrame.config(bg='cyan')
        
        self.lblCrono = Label(miFrame, text='0:0:0', font=('Arial', 50),background='cyan')
        self.lblCrono.place(x=50,y=10)
        miFrame.pack()

    def crono_inicio(self):
        for self.hora in range(24):
            for self.minuto in range(60):
                for self.segundo in range(60):
                    os.system('cls')
                    self.lblCrono.config(text=str(self.hora)+':'+str(self.minuto)+':'+str(self.segundo))
                    self.ventanaCrono.update()
                    time.sleep(1)
                    
# COSAS PARA AGREGAR AL CODIGO
# 1. AL APRETAR LA TECLA 'ESPACIO' INICIE EL BOTON 'Start' --- esto se puede hacer con el sitema de eventos
# 2. UN BOTON CON SU FUNCION PARA PARAR EL CRONOMETRO --- concurrencia para parar
