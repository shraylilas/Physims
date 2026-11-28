# I want to make a cookie-cutter framework that simulations can call in based on their needs
# E.g, a callable input-taking function, a graphing function, etcetera
# The idea is that I have my own "library" of things I can use to make my own simulations quickly (almost like 3B1B!)

from tkinter import *
import tkinter as tk
from tkinter import ttk

# It is an opportune time to learn object oriented programming

class SimulationInterface:
    def __init__(self, root, title):
        self.window = tk.Toplevel(root)
        self.window.title(title)
        self.window.geometry("600x400")
    
    def create_label(self, text):
         label = ttk.Label(self.window, text=text)
         label.pack()
         return label
    
    def create_entry(self, label_text, submit):
         label = ttk.Label(self.window, text=label_text)
         label.pack()

         entry = ttk.Entry(self.window)
         entry.pack()

         def data_entry():
               value = entry.get()
               submit(value)
         button = ttk.Button(self.window, text="Submit!", command=data_entry)
         button.pack()
         return entry
