import tkinter as tk
from tkinter import ttk, Menu
from tkinter import * #importa todo del tkinter
from tkinter import messagebox as mb
from Formularios.Notaciones2 import Notaciones2
#Este modulo c(rubik 2) es una copia de 'notaciones_rubik', para solucionar mi problema de \
#      'cannot import name 'X' from partially initialized module 'X' (most likely due to a circular import)' un fallo de import, por lo que cree
#              otro 'Rubik' para asi poderlo llamar en mi funcion de 'ver_algoritmos'. Lo malo de esto que el user solo podra regresar una vez a 'ver_algoritmos' (imagen_rubik)
from Formularios.Cronometro import Cronometro
class Rubik2():
    def __init__(self):
        self.ventanaRubik = tk.Tk()
        self.ventanaRubik.title('Algoritmos  3x3')
        self.ventanaRubik.geometry('415x660')
        self.ventanaRubik.resizable(False,False)
        self.ventanaRubik.iconbitmap("icono.ico")
        self.ventanaRubik.config(bg='Snow')
        self.agregar()

        self.menuOpciones()
        self.ventanaRubik.config(menu=self.menu)
        self.ventanaRubik.mainloop()

    def algoritCaso1(self):
        mb.showinfo("Caso 1","R U^2 R' U' R U' R'")
    def algoritCaso2(self):
        mb.showinfo("Caso 2","R U R' U R U^2 R'")
    def algoritCaso3(self):
        mb.showinfo("Caso 3","L F R' F' L' F R F'")
    def algoritCaso4(self):
        mb.showinfo("Caso 4","R^2 D R' U^2 R D' R' U^2 R^2")
    def algoritCaso5(self):
        mb.showinfo("Caso 5","L' U' L U' B U' L' U' L U B'")
    def algoritCaso6(self):
        mb.showinfo("Caso 6","F (R U R' U')*3 F'")
    def algoritCaso7(self):
        mb.showinfo("Caso 7","R U^2 R^2 U' R^2 U' R^2 U^2 R")
    def algoritCaso8(self):
        mb.showinfo("Horario","R' U R' U' R' U' R' U R U R^2")
    def algoritCaso9(self):
        mb.showinfo("Anti Horario","R^2 U' R' U' R U R U R U' R")
    def algoritCaso10(self):
        mb.showinfo("Parejas","M^2 U M^2 U M U^2 M^2 U^2 M U^2")
    def algoritCaso11(self):
        mb.showinfo("Cruz","M^2 U' M^2 U^2 M^2 U' M^2")

    def agregar(self):

        self.Titulo1 = ttk.Label(text='Casos:',font=('Cambria',20),foreground='Black',background='Snow')
        self.Titulo1.place(x=0,y=0)

        self.imgCaso1 = PhotoImage(file="caso1.gif")
        self.btnCaso1 = Button(image=self.imgCaso1,command=self.algoritCaso1).place(x=0,y=40)

        self.imgCaso2 = PhotoImage(file="caso2.gif")
        self.btnCaso2 = Button(image=self.imgCaso2,command=self.algoritCaso2).place(x=0,y=160)

        self.imgCaso3 = PhotoImage(file="caso3.gif")
        self.btnCaso3 = Button(image=self.imgCaso3,command=self.algoritCaso3).place(x=0,y=280)
        self.imgCaso4 = PhotoImage(file="caso4.gif")
        self.btnCaso4 = Button(image=self.imgCaso4,command=self.algoritCaso4).place(x=0,y=400)
        self.imgCaso5 = PhotoImage(file="caso5.gif")
        self.btnCaso5 = Button(image=self.imgCaso5,command=self.algoritCaso5).place(x=0,y=520)

        self.imgCaso6 = PhotoImage(file="caso6.gif")
        self.btnCaso6 = Button(image=self.imgCaso6,command=self.algoritCaso6).place(x=120,y=40)
        self.imgCaso7 = PhotoImage(file="caso7.gif")
        self.btnCaso7 = Button(image=self.imgCaso7,command=self.algoritCaso7).place(x=120,y=160)

        self.imgCaso8 = PhotoImage(file="caso8.gif")
        self.btnCaso8 = Button(image=self.imgCaso8,command=self.algoritCaso8).place(x=280,y=40)
        self.imgCaso9 = PhotoImage(file="caso9.gif")
        self.btnCaso9 = Button(image=self.imgCaso9,command=self.algoritCaso9).place(x=280,y=160)
        self.imgCaso10 = PhotoImage(file="caso10.gif")
        self.btnCaso10 = Button(image=self.imgCaso10,command=self.algoritCaso10).place(x=280,y=280)
        self.imgCaso11 = PhotoImage(file="caso11.gif")
        self.btnCaso11 = Button(image=self.imgCaso11,command=self.algoritCaso11).place(x=280,y=400)

    def menuOpciones(self):

        self.menu = Menu(self.ventanaRubik)
        self.menuinicio = Menu(self.menu,tearoff=0)
        self.menuinicio.add_command(label='Ver notaciones',command=self.ir_notaciones)
        self.menu.add_cascade(label='Inicio',menu=self.menuinicio)
        self.menuinicio.add_command(label='Cronometro',command=self.ir_cronometro)
        self.menuinicio.add_command(label='Salir',command=self.salir)

        self.menuInsta = Menu(self.menu,tearoff=0)
        self.menu.add_cascade(label='Informacion',menu=self.menuInsta)
        self.menuInsta.add_command(label='Instagram',command=self.Insta)
    def ir_notaciones(self):
        self.ventanaRubik.destroy()
        self.formNotaciones = Notaciones2()
    def ir_cronometro(self):
        self.ventanaRubik.destroy()
        self.formCrono = Cronometro()
    def salir(self):
        if mb.askyesno('Salir', 'Esta seguro de salir?'):
            self.ventanaRubik.destroy()
    def Insta(self):
        mb.showinfo('Echo por','@_jotaaperices_')