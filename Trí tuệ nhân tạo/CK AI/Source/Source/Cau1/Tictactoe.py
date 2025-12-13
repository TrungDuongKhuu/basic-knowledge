from math import inf as infinity
import random

# Constants
HUMAN = -1
COMP = +1
BOARD_SIZE = 8

class Problem:
    def __init__(self, size = BOARD_SIZE):
        self.size = size
        self.board = [[0 for _ in range(self.size)] for _ in range(self.size)]

    def actions(self, state):
        return [[x, y] for x, row in enumerate(state) for y, cell in enumerate(row) if cell == 0]
    
    def empty_cells(self):
        return [[x, y] for x, row in enumerate(self.board) for y, cell in enumerate(row) if cell == 0]
    
    def valid_move(self, x, y):
        return [x, y] in self.empty_cells()
    
    def set_move(self, x, y, player):
        if self.valid_move(x, y):
            self.board[x][y] = player
            return True
        return False
    
    def result(self, state, action, player):
        x, y = action
        new_board = [row[:] for row in state]
        new_board[x][y] = player
        return new_board

    def utility(self, state, player):
        if self.is_win(state, player) and player == COMP:
            return +100000
        elif self.is_win(state, player) and player == HUMAN:
            return -100000
        else:
            return self.evaluate(state, player)
        
    '''Hàm trả về giá trị đánh giá'''
    def evaluate(self, state, player):
        comp_score = 0
        human_score = 0
        opponent = -player
        
        for i in range(self.size):
            for j in range(self.size):
                if j + 3 < self.size:
                    cs, hs = self.evaluate_direction(state, i, j, 0, 1)
                    comp_score += cs
                    human_score += hs
                if i + 3 < self.size:
                    cs, hs = self.evaluate_direction(state, i, j, 1, 0)
                    comp_score += cs
                    human_score += hs
                if i + 3 < self.size and j + 3 < self.size:
                    cs, hs = self.evaluate_direction(state, i, j, 1, 1)
                    comp_score += cs
                    human_score += hs
                if i + 3 < self.size and j - 3 >= 0:
                    cs, hs = self.evaluate_direction(state, i, j, 1, -1)
                    comp_score += cs
                    human_score += hs

        # Trả về điểm số cho COMP trừ đi điểm số cho HUMAN
        return comp_score - human_score

    '''Hàm này tính điểm dựa trên lợi thế của AI hoặc người chơi'''
    def evaluate_direction(self, state, row, col, delta_row, delta_col):
        comp_score = 0
        human_score = 0
        comp_count = 0
        human_count = 0

        for step in range(4):
            x = row + step * delta_row
            y = col + step * delta_col

            if x < 0 or x >= self.size or y < 0 or y >= self.size:
                continue

            if state[x][y] == COMP:
                comp_count += 1
            elif state[x][y] == HUMAN:
                human_count += 1

        if comp_count > 0 and human_count > 0:
            return 0, 0

        if comp_count == 4:
            return 10000, 0
        elif human_count == 4:
            return 0, 10000

        if comp_count == 3 and human_count == 0:
            comp_score += 1000
        elif comp_count == 2 and human_count == 0:
            comp_score += 100
        elif comp_count == 1 and human_count == 0:
            comp_score += 10

        if human_count == 3 and comp_count == 0:
            human_score += 1000
        elif human_count == 2 and comp_count == 0:
            human_score += 100
        elif human_count == 1 and comp_count == 0:
            human_score += 10

        return comp_score, human_score
    
    def is_win(self, state, player):
        for i in range(BOARD_SIZE):
            for j in range(BOARD_SIZE - 3):
                if all(state[i][j+k] == player for k in range(4)):
                    return True
                if all(state[j+k][i] == player for k in range(4)):
                    return True

        for i in range(BOARD_SIZE - 3):
            for j in range(BOARD_SIZE - 3):
                if all(state[i+k][j+k] == player for k in range(4)):
                    return True

        for i in range(BOARD_SIZE - 3):
            for j in range(3, BOARD_SIZE):
                if all(state[i+k][j-k] == player for k in range(4)):
                    return True

        return False
    
    def terminal_test(self, state):
        return self.is_win(state, HUMAN) or self.is_win(state, COMP) or not any(0 in row for row in state)
        
class SearchStrategy:
    def alpha_beta_search(self, problem):
        def max_value(state, alpha, beta, depth):
            if problem.terminal_test(state) or depth == 0:
                return problem.utility(state, COMP), None

            v = -infinity
            best_action = None

            for action in problem.actions(state):
                new_state = problem.result(state, action, COMP)
                min_val, _ = min_value(new_state, alpha, beta, depth - 1)
                
                if min_val > v: # v = max(v, min_value(...))
                    v, best_action = min_val, action
                    
                if beta <= v:
                    break   
                alpha = max(alpha, v)
            return v, best_action

        def min_value(state, alpha, beta, depth):
            if problem.terminal_test(state) or depth == 0:
                return problem.utility(state, HUMAN), None

            v = infinity
            best_action = None
            
            for action in problem.actions(state):
                new_state = problem.result(state, action, HUMAN)
                max_val, _ = max_value(new_state, alpha, beta, depth - 1)
                
                if max_val < v: # v = min(v, max_value(...))
                    v, best_action = max_val, action
                    
                if v <= alpha:
                    break    
                beta = min(beta, v)
            return v, best_action

        depth = 2
        _, action = max_value(problem.board, -infinity, +infinity, depth)
        return action

class GameManager:
    def __init__(self, size):
        self.size = size
        self.problem = Problem(self.size)
        self.board = self.problem.board
        self.strategy = SearchStrategy()

    def ai_turn(self, c_choice, h_choice):
        if self.problem.terminal_test(self.board):
            return

        print(f'Computer turn [{c_choice}]')
        self.render(c_choice, h_choice)
        # Nếu Human đi nước đầu tiên, COMP sẽ chặn nước đó
        if sum(row.count(HUMAN) for row in self.board) == 1 and sum(row.count(COMP) for row in self.board) == 0:
            for i, row in enumerate(self.board):
                for j, num in enumerate(row):
                    if num == HUMAN:
                        human_position = (i, j)
                        break
            # Tìm các nước đi hợp lệ xung quanh nước đi của Human        
            valid_moves = []
            for dx in [-1, 0, 1]:
                for dy in [-1, 0, 1]:
                    if dx == 0 and dy == 0:
                        continue
                    new_x = human_position[0] + dx
                    new_y = human_position[1] + dy
                    if self.problem.valid_move(new_x, new_y):
                        valid_moves.append((new_x, new_y))
            # Chọn ngẫu nhiên 1 trong các nước đi hợp lệ
            if valid_moves:
                move = random.choice(valid_moves)
                self.problem.set_move(move[0], move[1], COMP)
        # COMP sẽ dùng thuật toán alpha_beta_search để tìm nước đi hợp lý
        else:
            move = self.strategy.alpha_beta_search(self.problem)
            self.problem.set_move(move[0],move[1], COMP)

    def human_turn(self, c_choice, h_choice):
        if self.problem.terminal_test(self.board):
            return

        print(f'Human turn [{h_choice}]')
        self.render(c_choice, h_choice)
        while True:
            try:
                move = input('Enter your move (row column): ').split(',')
                x, y = int(move[0].strip()), int(move[1].strip())
                if self.problem.valid_move(x, y):
                    self.problem.set_move(x, y, HUMAN)
                    break
                else:
                    print('Invalid move. The cell is not empty or out of bounds.')
            except (ValueError, IndexError):
                print('Invalid input. Please enter row and column separated by comma (e.g., 1,2).')

    def render(self, c_choice, h_choice):
        chars = {
            -1: h_choice,
            +1: c_choice,
            0: ' '
        }
        str_line = '-' * (4 * self.size + 1)
        print('\n    ' + '   '.join(map(str, range(self.size))))
        print(str_line)
        for i, row in enumerate(self.board):
            print(f"{i} | " + " | ".join(chars[cell] for cell in row) + " |")
            print(str_line)
        print(f"{c_choice}: Computer")
        print(f"{h_choice}: Human")
        print('\n')

    def play(self):
        h_choice = ''
        while h_choice not in ['O', 'X']:
            h_choice = input('Choose X or O\nChosen: ').upper()

        c_choice = 'O' if h_choice == 'X' else 'X'

        human_first = input('Do you want to start first? (y/n): ').strip().lower() == 'y'
        
        while not self.problem.terminal_test(self.board):
            if human_first:
                self.human_turn(c_choice, h_choice)
                if not self.problem.terminal_test(self.board):
                    self.ai_turn(c_choice, h_choice)
            else:
                self.ai_turn(c_choice, h_choice)
                if not self.problem.terminal_test(self.board):
                    self.human_turn(c_choice, h_choice)

         
        self.render(c_choice, h_choice)
        if self.problem.is_win(self.board, HUMAN):
            print('YOU WIN!')
        elif self.problem.is_win(self.board, COMP):
            print('YOU LOSE!')
        else:
            print('DRAW!')
            
            

if __name__ == '__main__':
    GameManager(BOARD_SIZE).play()
