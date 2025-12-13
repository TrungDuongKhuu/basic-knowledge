from math import inf as infinity
from random import randint
import platform
import time
from os import system

'''Khởi tạo các giá trị'''
HUMAN = -1 
COMP = +1
BOARD_SIZE = 8

'''Lớp Board giúp quản lý các phần về trạng thái bàn cờ'''
class Board:
    def __init__(self, size=BOARD_SIZE):
        self.size = size
        self.board = [[0 for _ in range(size)] for _ in range(size)]

    '''Hàm trả về các ô còn trống ~ actions trong lớp Problem'''
    def empty_cells(self):
        cells = []
        for x, row in enumerate(self.board):
            for y, cell in enumerate(row):
                if cell == 0:
                    cells.append([x, y])
        return cells

    '''Hàm kiểm tra nước đi đã tồn tại hay chưa'''
    def valid_move(self, x, y):
        if [x, y] in self.empty_cells():
            return True
        else:
            return False

    '''Hàm đánh dấu nước đi của AI và người'''
    def set_move(self, x, y, player):
        if self.valid_move(x, y):
            self.board[x][y] = player
            return True
        return False

    '''Kiểm tra xem trò chơi đã kết thúc chưa'''
    def terminal_test(self):
        return Game.game_over(self.board)

    '''Hàm tạo bàn cờ trên màn hình console'''
    def render(self, c_choice, h_choice):
        chars = {
            -1: h_choice,
            +1: c_choice,
            0: ' '
        }
        str_line = '----------------------------------------'

        print('\n    0   1   2   3   4   5   6   7')
        print(str_line)
        for i, row in enumerate(self.board):
            print(f"{i} |", end='')
            for cell in row:
                symbol = chars[cell]
                print(f" {symbol} |", end='')
            print('\n' + str_line)
        print(f"{c_choice}: Computer")
        print(f"{h_choice}: Human")
        print('\n')

    '''Hàm cập nhật giao diện bằng cách xóa rồi vẽ lại sau mỗi lượt'''
    def clean(self):
        os_name = platform.system().lower()
        if 'windows' in os_name:
            system('cls')
        else:
            system('clear')

'''Lớp Game để quản lý trò chơi'''
class Game:
    def __init__(self, board):
        self.board = board

    def wins(state, player):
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

    def game_over(state):
        temp_board = Board()
        temp_board.board = state
        return Game.wins(state, HUMAN) or Game.wins(state, COMP) or len(temp_board.empty_cells()) == 0

'''Lớp Problem để quản lý bài toán'''
class Problem:
    def __init__(self, board):
        self.board = board.board

    '''Hàm trả về các nước đi có thể đi (các ô còn trống)'''
    def actions(self, state):
        empty_cells = []
        for x in range(BOARD_SIZE):
            for y in range(BOARD_SIZE):
                if state[x][y] == 0:
                    empty_cells.append((x, y))
        return empty_cells

    '''Hàm này sắp xếp các nước đi có thể đi theo một thứ tự ưu tiên dựa trên giá trị utility của các trạng thái mới'''
    def actions_ordered(self, state, player):
        actions = self.actions(state)
        action_utilities = []
        for action in actions:
            new_state = self.result(state, action, player)
            if self.terminal_test(new_state):
                return [action]
            utility = self.utility(new_state, player)
            action_utilities.append((action, utility))

        if player == COMP:
            action_utilities.sort(key=lambda x: x[1], reverse=True)
        else:
            action_utilities.sort(key=lambda x: x[1])

        return [action for action, _ in action_utilities]

    '''Cập nhật trạng thái mới của bàn cờ'''
    def result(self, state, action, player):
        x, y = action
        new_board = [row[:] for row in state]
        new_board[x][y] = player
        return new_board

    '''Kiểm tra xem trò chơi đã kết thúc chưa'''
    def terminal_test(self, state):
        return Game.game_over(state)

    '''Hàm trả về giá trị utility'''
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

    '''Hàm này tính điểm dựa trên lợi thế của AI hoặc người chơi'''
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

    '''Hàm này thay đổi độ sâu nếu bàn cờ trở nên phức tạp hơn'''
    def get_dynamic_depth(self):
        depth = len(self.actions(self.board))
        if depth >= 56:
            return 2
        elif depth >= 30:
            return 2
        else:
            return 4

'''Lớp quản lý thuật toán'''
class SearchStrategy:
    def alpha_beta_search(self, problem):
        def max_value(state, alpha, beta, depth):
            if problem.terminal_test(state) or depth == 0:
                return problem.utility(state, COMP), None

            v = -infinity
            best_action = None

            for action in problem.actions_ordered(state, COMP):
                new_state = problem.result(state, action, COMP)
                if Game.wins(new_state, COMP):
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
            if problem.terminal_test(state) or depth == 0:
                return problem.utility(state, HUMAN), None

            v = infinity
            best_action = None

            for action in problem.actions_ordered(state, HUMAN):
                new_state = problem.result(state, action, HUMAN)
                if Game.wins(new_state, HUMAN):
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

'''Lớp chơi trò chơi'''
class GameManager:
    def __init__(self):
        self.board = Board(BOARD_SIZE)
        self.problem = Problem(self.board)
        self.strategy = SearchStrategy()

    '''Hàm ưu tiên thắng khi có cơ hội rõ rệt (không quan tâm điểm số)'''
    def find_winning_move(self, player):
        actions = self.problem.actions(self.board.board)
        for action in actions:
            potential_board = self.problem.result(self.board.board, action, player)
            if Game.wins(potential_board, player):
                return action
        return None

    '''Hàm trả về nước đi của AI'''
    def ai_turn(self, c_choice, h_choice):
        depth = len(self.board.empty_cells())
        if depth == 0 or Game.game_over(self.board.board):
            return

        self.board.clean()
        print(f'Computer turn [{c_choice}]')
        self.board.render(c_choice, h_choice)

        if depth == 64:
            x = 3
            y = 4
        else:
            winning_move = self.find_winning_move(COMP)
            if winning_move:
                x, y = winning_move
            else:
                block_move = self.find_winning_move(HUMAN)
                if block_move:
                    x, y = block_move
                else:
                    move = self.strategy.alpha_beta_search(self.problem)
                    x, y = move[0], move[1]

        self.board.set_move(x, y, COMP)
        time.sleep(.5)

    '''Hàm trả về nước đi của người chơi'''
    def human_turn(self, c_choice, h_choice):
        depth = len(self.board.empty_cells())
        if depth == 0 or Game.game_over(self.board.board):
            return

        self.board.clean()
        print(f'Human turn [{h_choice}]')
        self.board.render(c_choice, h_choice)

        while True:
            try:
                move = input('Enter your move (row, column): ').split(',')
                x = int(move[0].strip())
                y = int(move[1].strip())
                if self.board.valid_move(x, y):
                    break
                else:
                    print('Invalid move. The cell is not empty or out of bounds.')
            except (EOFError, KeyboardInterrupt):
                print('Bye')
                exit()
            except (ValueError, IndexError):
                print('Invalid input. Please enter row and column separated by comma (e.g., 1,2).')

        self.board.set_move(x, y, HUMAN)

    '''Hàm dùng xác định lượt chơi và giá trị của AI và người chơi'''
    def play(self):
        self.board.clean()
        h_choice = ''
        c_choice = ''

        while h_choice != 'O' and h_choice != 'X':
            try:
                print('')
                h_choice = input('Choose X or O\nChosen: ').upper()
            except (EOFError, KeyboardInterrupt):
                print('Bye')
                exit()
            except (KeyError, ValueError):
                print('Bad choice')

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

        while len(self.board.empty_cells()) > 0 and not Game.game_over(self.board.board):
            if human_first:
                self.human_turn(c_choice, h_choice)
                self.ai_turn(c_choice, h_choice)
            else:
                self.ai_turn(c_choice, h_choice)
                self.human_turn(c_choice, h_choice)

        if Game.wins(self.board.board, HUMAN):
            self.board.clean()
            print(f'Human turn [{h_choice}]')
            self.board.render(c_choice, h_choice)
            print('YOU WIN!')
        elif Game.wins(self.board.board, COMP):
            self.board.clean()
            print(f'Computer turn [{c_choice}]')
            self.board.render(c_choice, h_choice)
            print('YOU LOSE!')
        else:
            self.board.clean()
            self.board.render(c_choice, h_choice)
            print('DRAW!')

if __name__ == '__main__':
    GameManager().play()
