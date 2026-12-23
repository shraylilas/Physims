
from SimGUI import SimulationInterface
import numpy as np

class OhmsLaw(SimulationInterface):
    def __init__(self, root):
        super().__init__(root, "Ohm's Law Calculator")
        self.figure, self.axis, self.canvas = self.create_graph()

        self.create_inputs()
        self.results()

        self.V = None # Voltage / Potential Difference
        self.I = None # Current
        self.R = None # Resistance
        self.P = None # Power

    def create_inputs(self):
        self.Input_V = self.create_entry("Enter Potential Difference ")
        self.Input_I = self.create_entry("Enter Current ")
        self.create_button("Calculate!", self.calculate)

    def calculate(self):
        try:
             self.V = float(self.Input_V.get())
             self.I = float(self.Input_I.get())
        except ValueError:
            print("Invalid input ")
            return
        self.R = self.V/self.I
        self.P = self.V*self.I

        self.graphing()
        self.realtime_results()

    def graphing(self):
        voltage_intervals = np.linspace(0, self.V * 2, 100)
        current_intervals = voltage_intervals / self.R

        self.axis.clear()
        self.axis.plot(voltage_intervals, current_intervals)

        self.axis.set_xlabel("Voltage (V)")
        self.axis.set_ylabel("Current (A)")
        self.axis.set_title("Current vs Voltage")

        self.canvas.draw()

    def results(self):
        self.I_label = self.create_label("Resistance: ")
        self.P_label = self.create_label("Power: ")

    def realtime_results(self):
        self.I_label.config(text=f"Resistance: {self.R}")
        self.P_label.config(text=f"Power: {self.P}")
