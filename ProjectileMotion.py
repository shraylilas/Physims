from SimGUI import SimulationInterface
import math
import numpy as np

class ProjectileMotion(SimulationInterface):
    def __init__(self, root):
        super().__init__(root, "Projectile Motion")

        self.v0 = None
        self.theta = None
        self.mode = None
        self.figure, self.axis, self.canvas = self.create_graph()

        self.create_inputs()
        self.results()
        
    def create_inputs(self):
        self.Input_v0 = self.create_entry("Enter initial velocity")
        self.Slider_theta = self.create_slider("Launch angle (degrees)", 1, 89)
        self.create_button("Calculate!", self.calculate_motion)

    def calculate_motion(self):
        try:
             self.v0 = float(self.Input_v0.get())
             self.theta = float(self.Slider_theta.get())
        except ValueError:
             print("Invalid value entered")
             return
        if self.v0 <= 0:
             print("Velocity cannot be negative or equal to zero")
             return

        print(f"Initial velocity is {self.v0}")
        print(f"Launch angle is {self.theta}")

        self.calculate_motion_ideal()
        self.realtime_graph()
        self.realtime_results()

    def calculate_motion_ideal(self):
        g = 9.8
        angle = math.radians(self.theta)

        flight_time = (2*self.v0*math.sin(angle))/g

        self.time = np.linspace(0, flight_time, 100)

        self.x = self.v0*math.cos(angle)*self.time
        self.y = self.v0*math.sin(angle)*self.time - (1/2)*g*(self.time**2)
        return self.time, self.x, self.y

    def realtime_graph(self):
        self.axis.clear()
        self.axis.plot(self.x, self.y)
        self.axis.set_xlabel("Horizontal distance (m)")
        self.axis.set_ylabel("Vertical height (m)")
        self.axis.set_title("Projectile Motion")
        self.canvas.draw()

    def results(self):
        self.height_label = self.create_label("Max height: ")
        self.range_label = self.create_label("Horizontal range: ")
        self.time_label = self.create_label("Flight time: ")

    def realtime_results(self):
        self.height_label.config(text=f"Max height: {np.max(self.y):.2f}")
        self.range_label.config(text=f"Horizontal range: {self.x[-1]:.2f}")
        self.time_label.config(text=f"Flight time: {self.time[-1]:.2f}")
