import numpy as np
import cv2
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

class Problem:
    def __init__(self, filename):
        self.filename = filename
        self.state = self.load_state_space()

    def load_state_space(self):
        img = cv2.imread(self.filename, cv2.IMREAD_GRAYSCALE)
        img = cv2.resize(img, (0, 0), fx=0.25, fy=0.25)
        img = cv2.GaussianBlur(img, (5, 5), 0)
        self.h, self.w = img.shape
        self.X = np.arange(self.w)
        self.Y = np.arange(self.h)
        self.X, self.Y = np.meshgrid(self.X, self.Y)
        self.Z = img


    def show(self):
        fig = plt.figure(figsize=(8, 6))
        ax = fig.add_subplot(111, projection='3d')
        ax.plot_surface(self.X, self.Y, self.Z, rstride=1, cstride=1, cmap='viridis', edgecolor='none')
        plt.show()

    def draw_path(self, path):
        fig = plt.figure(figsize=(8, 6))
        ax = fig.add_subplot(111, projection='3d')
        ax.plot_surface(self.X, self.Y, self.Z, rstride=1, cstride=1, cmap='viridis', edgecolor='none')
        x_values = [point[0] for point in path]
        y_values = [point[1] for point in path]
        z_values = self.Z[y_values, x_values]
        ax.plot(x_values, y_values, z_values, color='red', zorder=3, linewidth=2)  # Plot path in red
        
        plt.show()
        

