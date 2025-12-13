from MapGame import MapGame
from SearchStrategy import SearchStrategy
import os

def run_algorithm():
    map_folder = 'Sample_input'  # Đặt tên thư mục chứa tập tin bản đồ
    map_file = os.path.join(map_folder, input("Enter map-file: ")) # Nhập input tên bản đồ cần chạy
    chosen_algorithm = input("Enter algorithm type ('A*' or 'UCS'): ") # Nhập input tên thuật toán muốn tìm kiếm
    map_pacman = MapGame(map_file)
    searchAgent = SearchStrategy()
    if chosen_algorithm == 'A*':
        actions, total_cost = searchAgent.search_AStar(map_pacman) # Thực hiện chiến lược tìm kiếm AStar
    elif chosen_algorithm == 'UCS':
        actions, total_cost = searchAgent.search_UCS(map_pacman) # Thực hiện chiến lược tìm kiếm UCS
    else:
        print("Invalid algorithm type. Please enter 'A*' or 'UCS'.")
        return

    searchAgent.visualize_pacman_movement(map_pacman, actions) # Thực hiện visualize từng action của Pacman
    print("Actions:", actions)
    print("Total Cost:", total_cost)

# main
run_algorithm()
