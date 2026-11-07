from tkinter import *
from tkinter import ttk
import math # For a small thing we'll see up ahead
root = Tk()

# Physims, version v.0.2
# What's changed from the first one? Not much, except the fact that the GUI works as it's supposed to.
# Now that the GUI works, I'm going to actually "make" the simulations

func = moles = projMotion = dimAnalysis = constantAcc = None # The idea is that eventually these functions will launch a separate Python file to actually run the simulation

root.title("Physims")
root.geometry("600x400")
# Starting size of the window ^^

root.columnconfigure(0, weight = 1)
root.rowconfigure(1, weight = 1)
# Just to stretch it along slightly

header = ttk.Frame(root)
header.grid(column=0, row=0, sticky = (N,E,W,S))
header.columnconfigure(0, weight=1)
Physims = ttk.Label(header, text="Physims")
Physims.grid(column=0, row=0)
# The header is going to be... well, the header. It's only job is to house the title and make sure it stays there

mainframe = ttk.Frame(root)
mainframe.grid(column=0, row=1, sticky = (N,E,W,S))
mainframe.columnconfigure(0, weight = 1)
mainframe.rowconfigure(0, weight = 1)
mainframe.columnconfigure(1, weight = 1)
mainframe.rowconfigure(1, weight = 1)
# You can picture the mainframe as being made of 4 blocks. We're going to fill each block with the launch button for our simulation, as you'll see

# So a simulation has its own list, which keeps some info about it. Index 0 is the label it'll have, Index 1 is the image, and Index 2 will refer to its launch function
Graphing_Functions = ["Graphing functions", "Placeholder image", func]
Projectile_Motion = ["Projectile motion", "Placeholder image", projMotion]
Moles_Calculator = ["Moles calculator", "Placeholder image", moles]
Dimensional_Analysis = ["Dimensional Analysis", "Placeholder image", dimAnalysis]
Graphing_ConstantAcceleration = ["Graphing constant acceleration", "Placeholder image", constantAcc]

# Our master list of simulations
# I'm doing it this way because it'll be easier to add more simulations down the line
# You may have noticed v.0.1 manually coding each frame, which is something this version avoids
simulations = [Graphing_Functions, Projectile_Motion, Moles_Calculator, Dimensional_Analysis, Graphing_ConstantAcceleration]
current_page = 0
sims_page = 4 # Basically I only want 4 simulations to show up per page. It was an arbitrary choice
total_pages = math.ceil(len(simulations)/4) # The math module is being used to round up this calculation. It shows how many pages we're gonna have in total
# Currently we have 5 simulations. So 5/4 = 1.25. Since we're rounding directly up, we get 2. So we need 2 pages.

def pages(current_page):
    presentation = [] # The simulations that'll actually be shown per page, i.e the first page will have the first four and so on
    j = current_page*sims_page
    k = j+sims_page
    for i in range(j,k): # we're trying to take entries in our master list 4 at a time. Because again, we decided on 4 sims per page
        if i >= len(simulations): 
            break
        else:
              presentation.append(simulations[i])    
    return presentation

card_frames = [] # The mainframe has 4 blocks. The tkinter frame data for each block with its corresponding simulation will be saved in this
def pagemaker(presentation): 
          for j, k in enumerate(presentation):
                  pager = ttk.Frame(mainframe)
                  pager.grid(column=(j%2), row=(j//2)) # To get them listed in a 1-2-3-4 manner
                  ttk.Label(pager, text=k[1]).grid(column=0, row=0)
                  ttk.Button(pager, text=k[0], command=k[2]).grid(column=0, row=1)
                  card_frames.append(pager)
# pagemaker makes the blocks based on the 4 simulations we have for this page

def display_page():
      global current_page # the global variable's being used because if we didn't -- Python would consider a new current_page that only exists within this function
      for frames in card_frames:
            frames.destroy() # To clear everything and prepare for the next page
      card_frames.clear()
      presentation = pages(current_page)
      pagemaker(presentation) # Running the page generation function 
      page_tracker.config(text=f"Page {current_page+1} of {total_pages}") # The navigation frame needs this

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

# Our navigation frame, which has the two buttons to go to the previous and next pages respectively, as well as a label to tell us which page we're on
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
display_page() # The moment of truth
root.mainloop()