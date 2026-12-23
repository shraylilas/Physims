# I want to make a cookie-cutter framework that simulations can call in based on their needs
# E.g, a callable input-taking function, a graphing function, etcetera
# The idea is that I have my own "library" of things I can use to make my own simulations quickly (almost like 3B1B!)

from tkinter import *
import tkinter as tk
from tkinter import ttk

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# It is an opportune time to learn object oriented programming

class SimulationInterface:
    def __init__(self, root, title):
        self.window = tk.Toplevel(root)
        self.window.title(title)
        self.window.geometry("600x400")

        self.mainframe = ttk.Frame(self.window, padding=15)
        self.mainframe.pack(fill='both', expand=True)
    
    def create_label(self, text):
         label = ttk.Label(self.mainframe, text=text)
         label.pack(pady=5)

         return label
    
    def create_entry(self, label_text):
         label = ttk.Label(self.mainframe, text=label_text)
         label.pack(pady=5)

         entry = ttk.Entry(self.mainframe)
         entry.pack(pady=5)

         return entry

    def create_button(self,text,function):
         button = ttk.Button(self.mainframe,text=text,command=function)
         button.pack(pady=5)

         return button

    def create_graph(self):
         figure = Figure(figsize=(6,4), dpi = 100)
         axis = figure.add_subplot(111) # rows, columns, positions

         canvas = FigureCanvasTkAgg(figure, master=self.mainframe)

         canvas.get_tk_widget().pack(fill='both', expand=True)

         return figure, axis, canvas

    def create_slider(self,label,minimum,maximum):
         ttk.Label(self.mainframe,text=label).pack()
         slider = tk.Scale(self.mainframe, from_ = minimum,
                           to = maximum, orient = "horizontal")
         slider.pack(pady=5)

         return slider