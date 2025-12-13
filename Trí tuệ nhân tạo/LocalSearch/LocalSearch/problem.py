import numpy as np
import cv2
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import random

class Problem:
    def __init__(self, filename):
        self.space = self.load_state_space(filename)
        
    def load_state_space(self, filename):
        img = cv2.imread(filename, cv2.IMREAD_GRAYSCALE)
        img = cv2.resize(img, (0, 0), fx=0.25, fy=0.25)
        img = cv2.GaussianBlur(img, (5, 5), 0)
        self.h, self.w = img.shape
        self.X = np.arange(self.w)
        self.Y = np.arange(self.h)
        self.Z = img
        return self.X, self.Y, self.Z

    def show(self):
        fig = plt.figure(figsize=(8, 6))
        ax = fig.add_subplot(111, projection='3d')
        ax.plot_surface(self.X, self.Y, self.Z, rstride=1, cstride=1, cmap='viridis', edgecolor='none')
        plt.show()

    def draw_path(self, path):
        X, Y, Z = self.X, self.Y, self.Z
        X, Y = np.meshgrid(X, Y)
        fig = plt.figure(figsize=(8, 6))
        ax = fig.add_subplot(111, projection='3d')
        ax.plot_surface(X, Y, Z, rstride=1, cstride=1, cmap='viridis', edgecolor='none')
        
        path_x = [state[0] for state in path]
        path_y = [state[1] for state in path]
        path_z = [state[2] for state in path]
    
        # Vẽ đường đi trên bề mặt 3D 
        ax.plot(path_x, path_y, path_z, 'r-', zorder=3, linewidth=0.5)
        plt.show()

    def get_successors(self, node):
        successors = []
        x, y, z = node.state
        if y > 0:
            successors.append((x, y-1, self.Z[y-1, x]))
        if y < self.h - 1:
            successors.append((x, y+1, self.Z[y+1, x]))
        if x > 0:
            successors.append((x-1, y, self.Z[y, x-1]))
        if x < self.w - 1:
            successors.append((x+1, y, self.Z[y, x+1]))
        return successors
        
    def get_initial_state(self):
        x = random.randint(0, self.w - 1)
        y = random.randint(0, self.h - 1)
        return (x, y, self.Z[y, x])
    
    def get_best_successor(self, successors):
        best_score = -1
        best_successor = None

        for successor in successors:
            x, y, z = successor
            if z > best_score:
                best_score = z
                best_successor = successor

        return best_successor
    
    def is_local_max(self, current, best_neighbor):
        return best_neighbor.get_value() <= current.get_value()
    
    def schedule(self, t):
        return 1 / (t ** 2)

class Node:
    def __init__(self, state):
        self.state = state
    
    def __str__(self):
        return str(self.state)
    
    def get_value(self):
        return self.state[2]