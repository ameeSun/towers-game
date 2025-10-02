import copy
import random
import pprint
import numpy as np
from itertools import permutations

class TowersHelper:
    def __init__(self, size):
        self.size = size
        self.board = [] # 2d array of the board
        self.all_solutions = []
        self.clue_dict = {}
        self.all_boards = []

    def check_solved(self, board) -> bool:
        # check if every row has numbers [1, 2, 3, 4, 5], one of each
        if board == None:
            return False

        for row in range(self.size):
            for col in range(self.size):
                if board[row][col] == 0:
                    return False

        for row in range(self.size):
            numbers_on_board = list(range(1, self.size+1))
            if sorted(board[row]) != numbers_on_board:
                return False
            # check that each clue in the first column in correct
            # print("straight")
            # print(self.check_row(board[row], self.clue_dict["left"][row]))
            if not self.check_row(board[row], self.clue_dict["left"][row]):
                return False
            # check that each clue in the last column is correct
            reversed_row = board[row][::-1]
            # print(reversed_row)
            # print("rev: ")
            # print(self.check_row(reversed_row, self.clue_dict["right"][row]))
            if not self.check_row(reversed_row, self.clue_dict["right"][row]):
                return False

        # check if every column has numbers [1, 2, 3, 4, 5], one of each
        for col in range(self.size):
            column = []
            for row in range(self.size):
                column.append(board[row][col])
            print(column)
            numbers_on_board = list(range(1, self.size+1))
            if sorted(column) != numbers_on_board:
                return False
            # check that each clue in the top row in correct
            if not self.check_row(column, self.clue_dict["top"][col]):
                return False

            reversed_col = column[::-1]
            # check that each clue in the bottom row is correct
            if not self.check_row(reversed_col, self.clue_dict["bottom"][col]):
                return False
        return True

    def get_board(self, difficulty):
        if difficulty == "easy":
            current_board = self.easy_gen_puzzle()
        elif difficulty == "hard":
            current_board = self.hard_gen_puzzle()
        self.gen_clues()
        return current_board

    def hard_gen_puzzle(self):
        maxi = 300
        numbers = np.arange(1,self.size+1)
        np.random.shuffle(numbers)
        arr = numbers.copy()[None,:]
        for i in range(maxi):
            np.random.shuffle(numbers)
            if (arr==numbers).any(): continue
            arr = np.concatenate((arr, numbers[None,:]),axis=0)
            if arr.shape[0]==self.size: break
        # latin_square = np.zeros((self.size,self.size), dtype=int)
        # temp = np.arange(1, self.size+1)
        # random.shuffle(temp)
        # for i in range(self.size):
        #     latin_square[i] = np.roll(temp, i)
        self.board = arr
        #print(self.board)

    def easy_gen_puzzle(self):
        latin_square = np.zeros((self.size,self.size), dtype=int)
        temp = np.arange(1, self.size+1)
        random.shuffle(temp)
        for i in range(self.size):
            latin_square[i] = np.roll(temp, i)
        self.board = latin_square
        #print(self.board)

    def is_valid_board(self, test_boardd = None):
        if test_boardd is None:
            test_boardd = self.board
        test_board = np.array(test_boardd)
        for i in range(len(test_board)):
            if len(list(set(test_board[i]))) != len(test_board[i]):
                return False
        for i in range(self.size):
            col = test_board[:,i]
            if len(list(set(col))) != len(col):
                return False
        return True

    def gen_all_latin_squares(self):
        num_list = []
        for i in range(self.size):
            num_list.append(i+1)
        p_num_list = permutations(num_list, self.size)
        poss_boards = permutations(p_num_list, self.size)
        valid_boards = []
        for p in poss_boards:
            if self.is_valid_board(p):
                valid_boards.append(p)
        return valid_boards

    def get_peak_valid_board(self):
        poss_valid = self.gen_all_latin_squares()
        peak_valid = []
        for puzz in poss_valid:
            if self.gen_clues_special(puzz) == self.clue_dict:
                peak_valid.append(puzz)
        return peak_valid

    def get_hint(self, mat):
        # check wrong first
        peak_valid = self.get_peak_valid_board()
        classified_peak = {}
        puzzle_count = 1
        work_puzz = []
        wrong = True

        # check if there is an error in the current board
        for puzz in peak_valid:
            classified_peak[puzzle_count] = []
            for i in range(len(mat)):
                for j in range(len(mat)):
                    if mat[i][j] != "" and mat[i][j] != 0 and int(puzz[i][j]) != int(mat[i][j]):
                        classified_peak[puzzle_count].append((i,j))
            if len(classified_peak[puzzle_count]) == 0:
                wrong = False
                work_puzz = puzz
                break

            puzzle_count +=1

        # if there is no error, randomly pick a clue to give the user of the number at a certain position
        if wrong == False:
            i = random.randrange(0, self.size)
            j = random.randrange(0, self.size)
            while work_puzz[i][j] == mat[i][j]:
                i = random.randrange(0, self.size)
                j = random.randrange(0, self.size)
            return (i,j), work_puzz[i][j]
        else: # if there is an error
            closest_puzz = []
            min_key = None
            for key in classified_peak.keys():
                if len(classified_peak[key] == 0):
                    continue
                if min_key == None or len(classified_peak[key]) < len(classified_peak[min_key]):
                    min_key = key
            if min_key is None:
                return None
            fix = random.choice(classified_peak[min_key])
            corr = peak_valid[min_key-1][fix[0]][fix[1]]
            return fix, corr

        # #to check for diagonal collisions, I should take the row and both subtract and add the column number to see where it ends up hitting
        # #to check for row collisions I need to see if all the numbers within the column list are idetical
        # size=5
        # col_list = []
        # for i in range(size):
        #     col_list.append(i+1)
        # matrix = []
        # for i in range(size+2):
        #     temp_list = []
        #     for j in range(size+2):
        #         temp_list.append(0)
        #     matrix.append(temp_list)
        # print(matrix)
        # tower_count = 1
        # for i in range(size):
        #      temp_col = col_list.copy()
        #      random.shuffle(temp_col)
        #      print(".")
        #      for j in range(size):
        #           print(",")
        #           if matrix[j+1][temp_col[0]] == 0:
        #             matrix[j+1][temp_col[0]] = tower_count
        #             temp_col.pop(0)
        #           else:
        #             while matrix[j+1][temp_col[0]] != 0:
        #                 random.shuffle(temp_col)
        #             matrix[j+1][temp_col[0]] = tower_count
        #             temp_col.pop(0)
        #      tower_count += 1

    def gen_clues(self):
        print(self.board)
        self.clue_dict["top"] = []
        self.clue_dict["bottom"] = []
        self.clue_dict["left"] = []
        self.clue_dict["right"] = []
        #loop to do left
        for i in range(len(self.board)):
            max = self.board[i][0]
            tower_count = 0
            for j in range(self.size):
                if self.board[i][j] >= max:
                    tower_count +=1
                    max = self.board[i][j]
            self.clue_dict["left"].append(tower_count)
        #loop to do right
        for i in range(len(self.board)):
            max = self.board[i][self.size-1]
            tower_count = 0
            for j in range(len(self.board)):
                if self.board[i][self.size-j-1] >= max:
                    tower_count +=1
                    max = self.board[i][self.size-j-1]
            self.clue_dict["right"].append(tower_count)
        #loop to do bottoms
        for i in range(len(self.board)):
            max = self.board[self.size-1][i]
            tower_count = 0
            for j in range(self.size):
                if self.board[self.size-j-1][i] >= max:
                    tower_count +=1
                    max = self.board[self.size-j-1][i]
            self.clue_dict["bottom"].append(tower_count)
        #top
        for i in range(len(self.board)):
            max = self.board[0][i]
            tower_count = 0
            for j in range(self.size):
                if self.board[j][i] >= max:
                    tower_count +=1
                    max = self.board[j][i]
            self.clue_dict["top"].append(tower_count)
        print(self.clue_dict)

    def gen_clues_special(self, puzz):
        tclue_dict = {}
        tclue_dict["top"] = []
        tclue_dict["bottom"] = []
        tclue_dict["left"] = []
        tclue_dict["right"] = []
        #loop to do left
        for i in range(self.size):
            max = puzz[i][0]
            tower_count = 0
            for j in range(self.size):
                if puzz[i][j] >= max:
                    tower_count +=1
                    max = puzz[i][j]
            tclue_dict["left"].append(tower_count)
        #loop to do right
        for i in range(self.size):
            max = puzz[i][self.size-1]
            tower_count = 0
            for j in range(self.size):
                if puzz[i][self.size-j-1] >= max:
                    tower_count +=1
                    max = puzz[i][self.size-j-1]
            tclue_dict["right"].append(tower_count)
        #loop to do bottoms
        for i in range(self.size):
            max = puzz[self.size-1][i]
            tower_count = 0
            for j in range(self.size):
                if puzz[self.size-j-1][i] >= max:
                    tower_count +=1
                    max = puzz[self.size-j-1][i]
            tclue_dict["bottom"].append(tower_count)
        #top
        for i in range(self.size):
            max = puzz[0][i]
            tower_count = 0
            for j in range(self.size):
                if puzz[j][i] >= max:
                    tower_count +=1
                    max = puzz[j][i]
            tclue_dict["top"].append(tower_count)
        return tclue_dict

    def check_row(self, row_list, clue_num):
        # keep track of highest seen yet in row, set this initially to the first index in row
        # define a counter at 1 (always will see the first tower)
        # loop through the row
        # if there is a number in the row that is higher than the highest seen, add 1 to counter
        # compare counter with the clue and return true/false
        highest_seen = row_list[0]
        counter = 1
        for number in row_list:
            if number > highest_seen:
                counter+=1
                highest_seen = number
        print(counter, clue_num)
        if counter == clue_num:
            return True
        return False
