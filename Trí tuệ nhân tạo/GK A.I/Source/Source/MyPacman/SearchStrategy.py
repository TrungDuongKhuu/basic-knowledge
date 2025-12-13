from MapGame import MapGame
import os
import copy
import time
from queue import PriorityQueue

class SearchStrategy:
    ''' Thuật toán AStar '''
    def search_AStar(self, map_game: MapGame):
        '''' Cài đặt thuật toán A* để tìm đường đi với hàm manhattan_distance là hàm h(n) '''
        start_state = map_game.get_start_state() # Lấy start state của bài toán từ phương thức get_start_state()        
        frontier = PriorityQueue() # Khởi tạo frontier để lưu các node đang xét với hàng đợi ưu tiên 
        frontier.put((0 + map_game.manhattan_distance(start_state), 0, start_state, []))  # (fn, gn, state, actions)
        explored = set() # Khởi tạo tập hợp explored
        
        while not frontier.empty(): # Lặp đến khi frontier rỗng
            fn, gn, current_state, actions = frontier.get()
            explored.add(current_state)
            goal_state = map_game.find_nearest_goal_state(current_state)
            
            if map_game.is_goal_state(current_state):  # Pacman đã ăn hết điểm mồi
                actions.append('Stop')
                return actions, gn
            
            if map_game.is_dot(current_state):
                map_game.update_map(current_state)  # Cập nhật bản đồ khi đạt được mục tiêu
                frontier = PriorityQueue()
                frontier.put((map_game.manhattan_distance(current_state), gn, current_state, actions))  # Reset frontier và put (h(current), g(current), current, actions))
                explored = set() # Reset set explored
                
            for next_state, direction, step_cost in map_game.get_successors(current_state):
                if next_state not in explored: # Kiểm tra next_state đã explored hay chưa
                    state_in_frontier = any(item[2] == next_state for item in frontier.queue)
                    if not state_in_frontier: # Kiểm tra next_state có trong frontier không
                        new_actions = actions + [direction] # Thêm action của next_state vào list actions
                        gn = gn + step_cost # Tính g(next) = g(current) + 1
                        hn = map_game.manhattan_distance(next_state) # Tính h(next)
                        fn = gn + hn # fn = g(next) + h(next)
                        frontier.put((fn, gn, next_state, new_actions)) # Put dữ liệu vào frontier

        return actions, gn
    
    ''' Thuật toán UCS '''
    def search_UCS(self, map_game: MapGame):
        '''' Cài đặt thuật toán BFS để tìm đường tất cả các điểm mồi có trong MapGame '''
        start_state = map_game.get_start_state() # Lấy vị trí của Pacman
        frontier = PriorityQueue()
        frontier.put((0, start_state, []))  # (cost, state, actions)
        explored = set()
        
        while not frontier.empty():
            gn, current_state, actions = frontier.get()
            explored.add(current_state)
            
            if map_game.is_goal_state(current_state): # Không còn điểm mồi nào trên bản đồ
                actions.append('Stop')
                return actions, gn
            
            if map_game.is_dot(current_state):
                map_game.update_map(current_state)  # Cập nhật bản đồ khi đạt được mục tiêu
                frontier = PriorityQueue()
                frontier.put((gn, current_state, actions))  # Reset frontier với cost, current state, actions
                explored = set() # Reset lại explored
         
            for next_state, direction, step_cost in map_game.get_successors(current_state):
                if next_state not in explored: # Kiểm tra next_state đã explored hay chưa
                    state_in_frontier = any(item[1] == next_state for item in frontier.queue)
                    if not state_in_frontier: # Kiểm tra next_state có trong frontier không
                        gn = gn + step_cost  # Tính g(next) = g(current) + 1
                        new_actions = actions + [direction]  # Thêm action của next_state vào list actions
                        frontier.put((gn, next_state, new_actions)) # Put dữ liệu vào frontier

        return [], 0

    ''' Định nghĩa các Hàm để Visualize các actions của Pacman '''
    def apply_action(self, current_state, action):
        '''Cập nhật trạng thái dựa trên hành động. '''
        x, y = current_state
        if action == 'North':  # Di chuyển lên
            return (x-1, y)
        elif action == 'South':  # Di chuyển xuống
            return (x+1, y)
        elif action == 'West':  # Di chuyển sang trái
            return (x, y-1)
        elif action == 'East':  # Di chuyển sang phải
            return (x, y+1)
        return current_state

    def clear_screen(self): 
        ''' Phương thức dùng để xóa màn hình console '''
        os.system('cls' if os.name == 'nt' else 'clear')

    def visualize_pacman_movement(self, map_game, actions): 
        ''' Phương thức dùng để mô phỏng chuyển động của Pacman '''
        display_map = copy.deepcopy(map_game.original_map)
        current_state = map_game.get_start_state()

        for action in actions:
            self.clear_screen() # Clear screen console để dễ dàng quan sát Pacman di chuyển
            next_state = self.apply_action(current_state, action) # Dựa vào actions để lấy bước đi tiếp theo của P
            display_map[current_state[0]][current_state[1]] = ' ' # Cập nhật vị trí vưa đi qua của P là rỗng
            display_map[next_state[0]][next_state[1]] = 'P' # Chuyển P tới vị trí mới
            self.print_map(display_map)  # Phương thức này sẽ in bản đồ khi cập nhật bước đi của P
            current_state = next_state
            time.sleep(0.05)
            
    def print_map(self, map_to_print): # Phương thức in bản đồ hiện tại
        for row in map_to_print:
            print("".join(row))
        print()
