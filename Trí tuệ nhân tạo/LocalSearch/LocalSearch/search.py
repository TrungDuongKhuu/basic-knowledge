import numpy as np
from problem import Problem, Node
import random
import math

class LocalSearchStrategy:
    ''' Thuật toán simulated_annealing_search '''
    def simulated_annealing_search(self, problem: Problem, schedule: callable) -> list:
        path = []
        current = Node(problem.get_initial_state())
        path.append(current.state) 
        for t in range(1, 10000):
            T = schedule(t)

            if T == 0:
                path.append(current.state)
                return path 
            
            successors = problem.get_successors(current)
            if not successors:
                print("No more successors.")
                break

            next_succ = Node(random.choice(successors))
            delta_E = next_succ.get_value() - current.get_value()

            if delta_E > 0:
                current = next_succ
            else:
                probability = math.exp(delta_E / T)
                if random.random() < probability:
                    current = next_succ
            path.append(current.state)
            
        return path
    
    ''' Thuật toán local_beam_search '''
    def local_beam_search(self, problem: Problem, k: int) -> list:
        path = []
        current = Node(problem.get_initial_state())
        print("initial_state = ", current)
        list_succ = []
        k_best_succ = []
        while True:
            successors  = problem.get_successors(current)
            list_succ.extend(successors)
            # Sắp xếp danh sách các kết quả theo thứ tự giảm dần của giá trị Z
            sorted_successors = sorted(list_succ, key=lambda state: state[2], reverse=True)
            # Chọn k phần tử tốt nhất từ danh sách đã sắp xếp
            k_best_succ = sorted_successors[:k]
            # Kiểm tra điều kiện dừng
            best_succ = Node(k_best_succ[0])
            if problem.is_local_max(current, best_succ):  # Kiểm tra xem phải là local max hay không
                path.append(current.state)
                return path  
            path.append(current.state)
            current = best_succ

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
            print("Path: ", path)
            print("Local max: z = ", z_value)
            print("---------------")
        return best_path
    
    ''' Thuật toán hill_clibming tìm kiếm cho một state '''
    def hill_climbing(self, problem: Problem):
        path = []
        current = Node(problem.get_initial_state())
        print("initial_state = ", current)
        while True:
            successors = problem.get_successors(current)
            best_succ = Node(problem.get_best_successor(successors))
            path.append(current.state)
            if problem.is_local_max(current, best_succ):
                path.append(current.state)
                return current.get_value(), path
            current = best_succ
        
        return current.get_value(), path
    
    
    ''' Hàm get_best_local_max trả về local max tốt nhất tìm được tỏng path'''
    def get_best_local_max(self, path: tuple) -> int:
        best_local_max = float('-inf')  
        for lst in path:
            if lst[2] > best_local_max:  
                best_local_max = lst[2]
        return best_local_max
