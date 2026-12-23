# Hooke's Law

from SimGUI import SimulationInterface
import numpy as np

class HookesLaw(SimulationInterface):
    def __init__(self, root):
        super().__init__(root, "Hooke's Law Calculator")
        self.figure, self.axis, self.canvas = self.create_graph()

        self.create_inputs()
        self.results()

        self.F = None # Applied force
        self.x = None # Extension
        self.k = None # Spring constant

    def create_inputs(self):
        self.Input_F = self.create_entry("Enter Applied Force (N) ")
        self.Input_k = self.create_entry("Enter Spring Constant (N/m) ")
        self.create_button("Calculate!", self.calculate)

    def calculate(self):
        try:
            self.F = float(self.Input_F.get())
            self.k = float(self.Input_k.get())
        except ValueError:
            print("Invalid input")
            return

        if self.k <= 0:
            print("Spring constant must be greater than zero")
            return

        self.x = self.F / self.k

        self.graphing()
        self.realtime_results()

    def graphing(self):
        extension_intervals = np.linspace(0, self.x * 2, 100)
        force_intervals = self.k * extension_intervals

        self.axis.clear()
        self.axis.plot(extension_intervals, force_intervals)

        self.axis.set_xlabel("Extension (m)")
        self.axis.set_ylabel("Force (N)")
        self.axis.set_title("Force vs Extension")

        self.canvas.draw()

    def results(self):
        self.x_label = self.create_label("Extension: ")
        self.F_label = self.create_label("Applied Force: ")

    def realtime_results(self):
        self.x_label.config(text=f"Extension: {self.x} m")
        self.F_label.config(text=f"Applied Force: {self.F} N")