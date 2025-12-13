from math import inf as infinity
from random import randint
import platform
import time
from os import system

HUMAN = -1
COMP = +1
BOARD_SIZE = 8
board = [[0 for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]

class Problem:
    def __init__(self, board):
        self.board = board
        
    def actions(self, state):
        empty_cells = []
        for x in range(8):
            for y in range(8):
                if state[x][y] == 0:
                    empty_cells.append((x, y))
        return empty_cells

    def actions_ordered(self, state, player):
        actions = self.actions(state)
        # Tạo các trạng thái mới và tính toán utility của chúng
        action_utilities = []
        for action in actions:
            new_state = self.result(state, action, player)
            if self.is_goal_state(new_state):
                return [action]  # Ưu tiên hành động chiến thắng
            utility = self.utility(new_state, player)
            action_utilities.append((action, utility))

        if player == COMP:
            action_utilities.sort(key=lambda x: x[1], reverse=True)
        else:
            action_utilities.sort(key=lambda x: x[1])

        return [action for action, _ in action_utilities]

    def result(self, state, action, player):
        x, y = action
        new_board = [row[:] for row in state]
        new_board[x][y] = player
        return new_board
    
    def is_goal_state(self, state):
        return game_over(state)
    
    def utility(self, state, player):
        score = 0
        opponent = -player
        
        for i in range(BOARD_SIZE):
            for j in range(BOARD_SIZE):
                if j + 3 < BOARD_SIZE:
                    score += self.evaluate_direction(state, player, i, j, 0, 1)
                    score -= self.evaluate_direction(state, opponent, i, j, 0, 1)
                if i + 3 < BOARD_SIZE:
                    score += self.evaluate_direction(state, player, i, j, 1, 0)
                    score -= self.evaluate_direction(state, opponent, i, j, 1, 0)
                if i + 3 < BOARD_SIZE and j + 3 < BOARD_SIZE:
                    score += self.evaluate_direction(state, player, i, j, 1, 1)
                    score -= self.evaluate_direction(state, opponent, i, j, 1, 1)
                if i + 3 < BOARD_SIZE and j - 3 >= 0:
                    score += self.evaluate_direction(state, player, i, j, 1, -1)
                    score -= self.evaluate_direction(state, opponent, i, j, 1, -1)
        
        return score

    def evaluate_direction(self, state, player, row, col, delta_row, delta_col):
        score = 0
        player_count = 0
        oppo_count = 0
        
        for step in range(4):
            x = row + step * delta_row
            y = col + step * delta_col
            
            if x < 0 or x >= BOARD_SIZE or y < 0 or y >= BOARD_SIZE:
                continue
            
            if state[x][y] == player:
                player_count += 1
            elif state[x][y] == -player:
                oppo_count += 1
        
        if player_count > 0 and oppo_count > 0:
            return 0
        
        if player_count == 4:
            return 100000
        elif oppo_count == 4:
            return -100000
        
        if player_count == 3 and oppo_count == 0:
            score += 1000
        elif player_count == 2 and oppo_count == 0:
            score += 100
        elif player_count == 1 and oppo_count == 0:
            score += 10
        
        if oppo_count == 3 and player_count == 0:
            score -= 1000
        elif oppo_count == 2 and player_count == 0:
            score -= 100
        elif oppo_count == 1 and player_count == 0:
            score -= 10
        
        return score

    
    def get_dynamic_depth(self):
        depth = len(self.actions(self.board))
        if depth >= 56:
            return 2
        elif depth >= 30:
            return 2
        else:
            return 4

class SearchStrategy:
    def alpha_beta_search(self, problem):
        def max_value(state, alpha, beta, depth):
            if problem.is_goal_state(state) or depth == 0:
                return problem.utility(state, COMP), None

            v = -infinity
            best_action = None

            for action in problem.actions_ordered(state, COMP):
                new_state = problem.result(state, action, COMP)
                if wins(new_state, COMP):
                    return problem.utility(new_state, COMP), action
                
                min_val, _ = min_value(new_state, alpha, beta, depth - 1)
                
                if min_val > v:
                    v = min_val
                    best_action = action
                alpha = max(alpha, v)
                if beta <= alpha:
                    break
            return v, best_action

        def min_value(state, alpha, beta, depth):
            if problem.is_goal_state(state) or depth == 0:
                return problem.utility(state, HUMAN), None

            v = infinity
            best_action = None

            for action in problem.actions_ordered(state, HUMAN):
                new_state = problem.result(state, action, HUMAN)
                if wins(new_state, HUMAN):
                    return problem.utility(new_state, HUMAN), action
                
                max_val, _ = max_value(new_state, alpha, beta, depth - 1)
                if max_val < v:
                    v = max_val
                    best_action = action
                beta = min(beta, v)
                if beta <= alpha:
                    break
            return v, best_action

        depth = problem.get_dynamic_depth()
        return max_value(problem.board, -infinity, +infinity, depth)[1]


def wins(state, player):
    # Kiểm tra hàng và cột
    for i in range(BOARD_SIZE):
        for j in range(BOARD_SIZE - 3):  # Tránh lặp quá biên
            if all(state[i][j+k] == player for k in range(4)):  # Kiểm tra hàng ngang
                return True
            if all(state[j+k][i] == player for k in range(4)):  # Kiểm tra cột dọc
                return True
    
    # Kiểm tra đường chéo chính
    for i in range(BOARD_SIZE - 3):  # Tránh lặp quá biên
        for j in range(BOARD_SIZE - 3):
            if all(state[i+k][j+k] == player for k in range(4)):
                return True
            
    # Kiểm tra đường chéo phụ
    for i in range(BOARD_SIZE - 3):  # Tránh lặp quá biên
        for j in range(3, BOARD_SIZE):
            if all(state[i+k][j-k] == player for k in range(4)):
                return True
            
    return False
            
def game_over(state):
    return wins(state, HUMAN) or wins(state, COMP) or len(empty_cells(state)) == 0

def empty_cells(state):
    cells = []
    for x, row in enumerate(state):
        for y, cell in enumerate(row):
            if cell == 0:
                cells.append([x, y])
    return cells

def valid_move(x, y):
    if [x, y] in empty_cells(board):
        return True
    else:
        return False

def set_move(x, y, player):
    if valid_move(x, y):
        board[x][y] = player
        return True
    return False

def clean():
    os_name = platform.system().lower()
    if 'windows' in os_name:
        system('cls')
    else:
        system('clear')

def render(state, c_choice, h_choice):
    chars = {
        -1: h_choice,
        +1: c_choice,
        0: ' '
    }
    str_line = '----------------------------------------'

    print('\n    0   1   2   3   4   5   6   7')
    print(str_line)
    for i, row in enumerate(state):
        print(f"{i} |", end='')
        for cell in row:
            symbol = chars[cell]
            print(f" {symbol} |", end='')
        print('\n' + str_line)
    print(f"{c_choice}: Computer")
    print(f"{h_choice}: Human")
    print('\n')

def ai_turn(c_choice, h_choice):
    depth = len(empty_cells(board))
    if depth == 0 or game_over(board):
        return

    clean()
    print(f'Computer turn [{c_choice}]')
    render(board, c_choice, h_choice)

    if depth == 64:
        x = 3
        y = 4
    else:
        problem = Problem(board)
        move = detect_and_block_threat(problem)
        if not move:
            move = SearchStrategy().alpha_beta_search(problem)
        x, y = move[0], move[1]

    set_move(x, y, COMP)
    time.sleep(.5)

def detect_and_block_threat(problem):
    actions = problem.actions(board)
    for action in actions:
        potential_board = problem.result(board, action, HUMAN)
        if wins(potential_board, HUMAN):
            return action
    return None


def human_turn(c_choice, h_choice):
    depth = len(empty_cells(board))
    if depth == 0 or game_over(board):
        return

    clean()
    print(f'Human turn [{h_choice}]')
    render(board, c_choice, h_choice)

    while True:
        try:
            move = input('Enter your move (row, column): ').split(',')
            x = int(move[0].strip()) 
            y = int(move[1].strip()) 
            if valid_move(x, y):
                break
            else:
                print('Invalid move. The cell is not empty or out of bounds.')
        except (EOFError, KeyboardInterrupt):
            print('Bye')
            exit()
        except (ValueError, IndexError):
            print('Invalid input. Please enter row and column separated by comma (e.g., 1,2).')

    set_move(x, y, HUMAN)

def main():
    clean()
    h_choice = ''  # X or O
    c_choice = ''  # X or O
    first = ''  # if human is the first

    # Human chooses X or O to play
    while h_choice != 'O' and h_choice != 'X':
        try:
            print('')
            h_choice = input('Choose X or O\nChosen: ').upper()
        except (EOFError, KeyboardInterrupt):
            print('Bye')
            exit()
        except (KeyError, ValueError):
            print('Bad choice')

    # Setting computer's choice
    if h_choice == 'X':
        c_choice = 'O'
    else:
        c_choice = 'X'

    while True:
        try:
            human_starts = input('Do you want to start first? (y/n): ').strip().lower()
            if human_starts in ['y', 'n']:
                break
            else:
                print('Invalid input. Please enter either "y" or "n".')
        except (EOFError, KeyboardInterrupt):
            print('Bye')
            exit()

    human_first = human_starts == 'y'

    while len(empty_cells(board)) > 0 and not game_over(board):
        if human_first:
            human_turn(c_choice, h_choice)
            ai_turn(c_choice, h_choice)
        else:
            ai_turn(c_choice, h_choice)
            human_turn(c_choice, h_choice)

    if wins(board, HUMAN):
        clean()
        print(f'Human turn [{h_choice}]')
        render(board, c_choice, h_choice)
        print('YOU WIN!')
    elif wins(board, COMP):
        clean()
        print(f'Computer turn [{c_choice}]')
        render(board, c_choice, h_choice)
        print('YOU LOSE!')
    else:
        clean()
        render(board, c_choice, h_choice)
        print('DRAW!')

if __name__ == '__main__':
    main()