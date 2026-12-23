# Circular motion

from SimGUI import SimulationInterface
import math as math
import numpy as np

class CircularMotion(SimulationInterface):
    def __init__(self, root):
        super().__init__(root, "Circular Motion")

        self.r = None # radius
        self.omega = None # angular velocity
        self.t = None # time

        self.figure, self.axis, self.canvas = self.create_graph()
        self.create_inputs()
        self.results()
        
    def create_inputs(self):
        self.Input_r= self.create_entry("Enter radius ")
        self.Input_omega = self.create_entry("Enter angular velocity ")
        self.Input_t = self.create_entry("Enter time (s)")

        self.create_button("Calculate!", self.calculate)
    
    def calculate(self):
        try:
             self.r = float(self.Input_r.get())
             self.omega = float(self.Input_omega.get())
             self.t = float(self.Input_t.get())
        except ValueError:
             print("Invalid value entered")
             return
        if self.r <= 0:
             print("Radius cannot be negative or equal to zero")
             return

        self.calculate_motion()
        self.realtime_graph()
        self.realtime_results()

    def calculate_motion(self):
        self.theta = self.omega*self.t
        self.v = math.fabs(self.omega)*self.r # linear velocity

        if math.fabs(self.omega) == 0:
            self.omega = 0
            self.T = 0 # Period 
        else:
            self.T = (2*math.pi)/math.fabs(self.omega) # Period 
        
        self.a_c = (self.omega**2)*self.r # centripetal acceleration
        self.f = math.fabs(self.omega)/(2*math.pi) # Frequency
        self.N = math.fabs(self.omega*self.t)/(2*math.pi) # Revolutions

    def results(self):
        self.theta_label = self.create_label("Angular displacement: ")
        self.v_label = self.create_label("Linear velocity: ")
        self.a_c_label = self.create_label("Centripetal acceleration: ")
        self.T_label = self.create_label("Period: ")
        self.f_label = self.create_label("Frequency: ")
        self.N_label = self.create_label("Revolutions: ")

    def realtime_graph(self):
        self.axis.clear()

        theta_intervals = np.linspace(0, 2*np.pi, 500)

        x_final = self.r*np.cos(self.omega*self.t)
        y_final = self.r*np.sin(self.omega*self.t)

        x_axis = self.r*np.cos(theta_intervals)
        y_axis = self.r*np.sin(theta_intervals)

        self.axis.scatter(x_final, y_final, color="red")


        self.axis.plot(x_axis, y_axis)
        self.axis.set_xlabel("Horizontal position")
        self.axis.set_ylabel("Vertical position")
        self.axis.set_title("Circular Motion")
        self.axis.set_aspect('equal')
        self.canvas.draw()

    def realtime_results(self):
        self.theta_label.config(text = f"Angular displacement: {self.theta}")
        self.v_label.config(text = f"Linear velocity: {self.v}")
        self.a_c_label.config(text = f"Centripetal acceleration: {self.a_c}")
        self.T_label.config(text = f"Period: {self.T}")
        self.f_label.config(text = f"Frequency: {self.f}")
        self.N_label.config(text = f"Revolutions: {self.N}")