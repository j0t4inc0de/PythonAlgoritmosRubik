## notaciones_rubik.py

import tkinter as tk
from tkinter import Menu
from tkinter import PhotoImage
from tkinter import *
from Formularios.Rubik2Copia import Rubik2
class Notaciones():
    def __init__(self):

        self.ventanaNotacion = tk.Tk()
        self.ventanaNotacion.title('Notación del 3x3')
        self.ventanaNotacion.geometry('465x236')
        self.ventanaNotacion.resizable(False,False)
        self.ventanaNotacion.iconbitmap("icono.ico")
        self.ventanaNotacion.config(bg='Snow')
        self.agregar()
        self.menuOpciones2()
        self.ventanaNotacion.config(menu=self.menu)
        self.ventanaNotacion.mainloop()
    def agregar(self):
        self.imgNotacion = PhotoImage(file='Notaciones.gif')
        self.img_notacion = Button(image=self.imgNotacion).place(x=0,y=0)
        self.imgNotacionPrimas = PhotoImage(file='NotacionesPrimas.gif')
        self.img_notacionPrimas = Button(image=self.imgNotacionPrimas).place(x=229,y=0)
    def menuOpciones2(self):
        self.menu = Menu(self.ventanaNotacion)
        self.menuIr = Menu(self.menu,tearoff=0)
        self.menu.add_cascade(label='Inicio',menu=self.menuIr)
        self.menuIr.add_command(label='Ver algoritmos',command=self.ir_algoritmos)
    def ir_algoritmos(self):
        self.ventanaNotacion.destroy()
        self.formAlgoritmos = Rubik2()