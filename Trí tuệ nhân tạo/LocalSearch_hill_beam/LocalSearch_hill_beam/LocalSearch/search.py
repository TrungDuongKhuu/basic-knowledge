import numpy as np
from problem import Problem
import random
import math

class LocalSearchStrategy:
    ''' Thuật toán simulated_annealing_search '''
    def simulated_annealing_search(self, problem: Problem, schedule) -> list:
        path = []
        current = problem.get_initial_state()
        path.append(current)  # Add initial state to the path
        for t in range(1, 1000):
            T = schedule(t)

            if T == 0:
                break  # Terminate search when temperature reaches 0

            successors = problem.get_successors(current)
            if not successors:
                print("No more successors.")
                break

            next_state = random.choice(successors)
            delta_E = next_state[2] - current[2]

            if delta_E > 0:
                current = next_state
            else:
                probability = math.exp(delta_E / T)
                if random.random() < probability:
                    current = next_state
            path.append(current)

        return path

    def schedule(self, t):
        return 1/ (t**2) 


    ''' Thuật toán local_beam_search '''
    def local_beam_search(self, problem: Problem, k: int) -> list:
        path = []
        current = problem.get_initial_state()
        print("initial_state = ", current)
        list_succ = []
        k_best_succ = []
        while True:
            successors = problem.get_successors(current)
            list_succ.extend(successors)
            # Sắp xếp danh sách các kết quả theo thứ tự giảm dần của giá trị Z
            sorted_successors = sorted(list_succ, key=lambda state: state[2], reverse=True)
            # Chọn k phần tử tốt nhất từ danh sách đã sắp xếp
            k_best_succ = sorted_successors[:k]           
            # Kiểm tra điều kiện dừng
            # Lưu lại thông tin cho đường đi
            path.append([current[0], current[1], current[2]])
            if problem.is_local_max(current, k_best_succ[0]):  # Kiểm tra xem phải là local max hay không
                break  
            current = k_best_succ[0]

        return path
    
    ''' Thuật toán random_restart_hill_climbing '''
    def random_restart_hill_climbing(self, problem: Problem, num_trial: int) -> list:
        best_z_value = -1
        best_path = []
        for _ in range(num_trial):
            z_value, path = self.hill_climbing(problem)
            if z_value > best_z_value:
                best_path = path
                best_z_value = z_value
            print("Local max: z = ", z_value)
            print("Path: ", path)
            print("---------------")
        return best_path
    
    def hill_climbing(self, problem: Problem):
        path = []
        current = problem.get_initial_state()
        print("initial_state = ", current)
        while True:
            successors = problem.get_successors(current)
            best_neighbor = problem.get_best_successor(successors)
            # Lưu lại thông tin cho đường đi
            path.append([current[0], current[1], current[2]])
            if problem.is_local_max(current, best_neighbor):
                path.append([current[0], current[1], current[2]])
                break
            current = best_neighbor
        
        return current[2], path
            
