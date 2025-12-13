from problem import Problem
from search import SimulatedAnnealingSearch

# Tạo một đối tượng Problem từ tệp ảnh 'monalisa.jpg'
problem = Problem('monalisa.jpg')

# Hiển thị không gian trạng thái
print("Displaying state space:")

sa_search = SimulatedAnnealingSearch()
initial_x = 0  # Initial x coordinate
initial_y = 0  # Initial y coordinate
path = sa_search.simulated_annealing_search(problem, initial_x, initial_y)
print(path) 
problem.draw_path(path)
