
from tkinter import *
from tkinter import ttk
import math
import os

from ProjectileMotion import ProjectileMotion
from ConstantAcceleration import ConstantAcceleration
from CircularMotion import CircularMotion
from OhmsLaw import OhmsLaw
from HookesLaw import HookesLaw

root = Tk()

# Physims, version v.0.2
# What's changed from the first one? Not much, except the fact that the GUI works as it's supposed to.
# Now that the GUI works, I'm going to actually "make" the simulations

func = moles = dimAnalysis = None

def launch_ProjectileMotion():
      ProjectileMotion(root)

def launch_ConstantAcceleration():
      ConstantAcceleration(root)

def launch_CircularMotion():
      CircularMotion(root)

def launch_OhmsLaw():
      OhmsLaw(root)

def launch_HookesLaw():
      HookesLaw(root)

root.title("Physims")
root.geometry("600x400")

root.columnconfigure(0, weight = 1)
root.rowconfigure(1, weight = 1)

header = ttk.Frame(root)
header.grid(column=0, row=0, sticky = (N,E,W,S))
header.columnconfigure(0, weight=1)
Physims = ttk.Label(header, text="Physims")
Physims.grid(column=0, row=0)

mainframe = ttk.Frame(root)
mainframe.grid(column=0, row=1, sticky = (N,E,W,S))
mainframe.columnconfigure(0, weight = 1)
mainframe.rowconfigure(0, weight = 1)
mainframe.columnconfigure(1, weight = 1)
mainframe.rowconfigure(1, weight = 1)

# Index 0 = Label, Index 1 = Image path, Index 2 = Launch function

Graphing_Functions = ["Hooke's Law Calculator", "C:/Users/shray/OneDrive/Desktop/Physims/Hooke.png", launch_HookesLaw]
Projectile_Motion = ["Projectile motion", "C:/Users/shray/OneDrive/Desktop/Physims/Projectiles.png", launch_ProjectileMotion]
Moles_Calculator = ["Circular Motion", "C:/Users/shray/OneDrive/Desktop/Physims/Circulars.png", launch_CircularMotion]
Dimensional_Analysis = ["Ohm's Law Calculator", "C:/Users/shray/OneDrive/Desktop/Physims/Ohms.png", launch_OhmsLaw]
Graphing_ConstantAcceleration = ["Graphing constant acceleration", "C:/Users/shray/OneDrive/Desktop/Physims/ConstantAccel.png", launch_ConstantAcceleration]

# Our master list of simulations
simulations = [Graphing_Functions, Projectile_Motion, Moles_Calculator, Dimensional_Analysis, Graphing_ConstantAcceleration]

current_page = 0
sims_page = 4
total_pages = math.ceil(len(simulations)/4)

def pages(current_page):
    presentation = []
    j = current_page*sims_page
    k = j+sims_page
    for i in range(j,k):
        if i >= len(simulations):
            break
        else:
              presentation.append(simulations[i])
    return presentation

card_frames = []

def pagemaker(presentation):
          for j, k in enumerate(presentation):
                  pager = ttk.Frame(mainframe)
                  pager.grid(column=(j%2), row=(j//2))

                  if k[1] is not None:
                        image_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), k[1])
                        img = PhotoImage(file=image_path)

                        image_label = ttk.Label(pager, image=img)
                        image_label.image = img
                        image_label.grid(column=0, row=0)
                  else:
                        ttk.Label(pager, text="No image available").grid(column=0, row=0)

                  ttk.Button(pager, text=k[0], command=k[2]).grid(column=0, row=1)
                  card_frames.append(pager)

# pagemaker makes the blocks based on the 4 simulations we have for this page

def display_page():
      global current_page
      for frames in card_frames:
            frames.destroy()
      card_frames.clear()
      presentation = pages(current_page)
      pagemaker(presentation)
      page_tracker.config(text=f"Page {current_page+1} of {total_pages}")

# To go to the previous page
def prev_page():
      global current_page
      if current_page > 0:
            current_page -= 1
            display_page()

# To go to the next page
def next_page():
      global current_page
      if current_page < total_pages - 1:
            current_page += 1
            display_page()

# Navigation frame
navi = ttk.Frame(root)
navi.grid(column=0, row=2, sticky = (N,E,W,S))
navi.columnconfigure(0, weight = 1)
navi.columnconfigure(1, weight = 1)
navi.columnconfigure(2, weight = 1)

page_tracker = ttk.Label(navi, text=f"Page {current_page+1} of {total_pages}")
page_tracker.grid(column=1, row=0, sticky=(N))

ttk.Button(navi, text="Previous page", command=prev_page).grid(column=0, row=0, sticky=(N))
ttk.Button(navi, text="Next page", command=next_page).grid(column=2, row=0, sticky=(N))

mainframe.columnconfigure(0, weight = 1)
mainframe.rowconfigure(0, weight = 1)

display_page()
root.mainloop()
