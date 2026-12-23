from SimGUI import SimulationInterface
import numpy as np

class ConstantAcceleration(SimulationInterface):
    def __init__(self, root):
        super().__init__(root, "Constant Acceleration")
        self.figure, self.axis, self.canvas = self.create_graph()

        self.create_inputs()
        self.results()

        self.v_ini = None # initial velocity
        self.a = None # acceleration
        self.t = None # time

    def create_inputs(self):
        self.Input_v_ini = self.create_entry("Enter initial velocity ")
        self.Input_a = self.create_entry("Enter acceleration ")
        self.Input_t = self.create_entry("Enter time ")

        self.create_button("Calculate!", self.calculate)

    def calculate(self):
        try:
             self.v_ini = float(self.Input_v_ini.get())
             self.a = float(self.Input_a.get())
             self.t = float(self.Input_t.get())
        except ValueError:
             print("Invalid value entered")
             return

        if self.v_ini <= 0:
             print("Velocity cannot be negative or equal to zero")
             return
        
        print(f"Initial velocity is {self.v_ini}")
        print(f"Acceleration is {self.a}")
        print(f"Time of whole motion is {self.t}")
        
        self.calculate_motion()
        self.realtime_graph()
        self.realtime_results()
        
    def results(self):
        self.v_fin_label = self.create_label("Final velocity: ")
        self.displacement_label = self.create_label("Displacement: ")
        self.v_avg_label = self.create_label("Average velocity: ")

    def calculate_motion(self):
        self.v_fin = self.v_ini + (self.a * self.t)
        self.displacement = self.v_ini*self.t + (0.5)*(self.a)*(self.t**2)
        self.v_avg = (self.v_ini+self.v_fin)/2

    def realtime_graph(self):
        time_intervals = np.linspace(0, self.t, 100)
        velocity_intervals = self.v_ini + (self.a*time_intervals)

        self.axis.clear()
        self.axis.plot(time_intervals, velocity_intervals)
        self.axis.set_xlabel("Time (s)")
        self.axis.set_ylabel("Velocity (m/s)")
        self.axis.set_title("Constant Acceleration")
        self.canvas.draw()

    def realtime_results(self):
        self.v_fin_label.config(text=f"Final velocity: {self.v_fin}")
        self.displacement_label.config(text=f"Displacement: {self.displacement}")
        self.v_avg_label.config(text=f"Average velocity: {self.v_avg}")

