from TowersHelper import TowersHelper
import time

class Towers:
    def __init__(self):
        self.size = 0
        self.__board = []
        self.placed_numbers = None
        self.title = "Towers"

        self.helper = None # can't initialize helper yet bc the board size is unknown until user passes in
        self.start_time = None # will help determine the total time it takes for the user to solve the puzzle
        self.id = 0
        self.difficulty = None
        self.cur = None
        self.username = None

    @property
    def board(self):
        return self.__board

    def create_board(self, size, difficulty, username):
        self.username = username
        self.size = size
        self.difficulty = difficulty
        self.total_spots = self.size**2
        self.__board = [0] * self.total_spots
        self.helper = TowersHelper(self.size)
        self.cur = self.helper.get_board(self.difficulty)
        self.placed_numbers = [["" for c in range(self.size)] for r in range(self.size)]
        self.start_time = time.time() # when the board is created, the timer starts

    def html(self):
        '''HTML-formatted board'''
        # symbols_list = list(self.symbols.keys())
        board_str='''<style>
            table {
                border-collapse: collapse;
            }
            th,
            td {
                border: 1px solid black;
                text-align: center;
                width: 35px;
                height: 35px;
                font-size: 25px;
            }
            input[type="text"] {
                border: none;
                outline: none;
                text-align: center;
            }

        </style>
        <table>'''
        if self.helper.clue_dict != []:
            board_str+='<tr><td style="background-color:black;" id="na">' # null square
            # add clues on the top of the table
            for i in range(len(self.helper.clue_dict["top"])):
                top_clue = self.helper.clue_dict["top"][i]
                board_str += f'<td style="background-color:LightPink;" id="top_clue_{i}">{top_clue}</td>\n'
            board_str+='<td style="background-color:black;" id="na">'
            board_str+="</tr>"

            for i in range(self.size):
                board_str+="<tr>"
                # add clues on the left of the table
                left_clue = self.helper.clue_dict["left"][i]
                board_str += f'<td style="background-color:pink;" id="left_clue_{i}">{left_clue}</td>\n'

                # let the user type in numbers for the central grid
                for c in range(self.size):
                    number = str(self.placed_numbers[i][c])
                    board_str += f'<td><input type="text" id="{i}_{c}" value="{number}" size="1" maxlength="1"></td>\n'

                # add clues on the right of the table
                right_clue = self.helper.clue_dict["right"][i]
                board_str += f'<td style="background-color:pink;" id="left_clue_{i}">{right_clue}</td>\n'
                board_str+="</tr>"

            # add clues to the bottom of the table
            board_str+='<tr><td style="background-color:black;" id="na">' # null square
            for i in range(len(self.helper.clue_dict["bottom"])):
                bottom_clue = self.helper.clue_dict["bottom"][i]
                board_str += f'<td style="background-color:pink;" id="top_clue_{i}">{bottom_clue}</td>\n'
            board_str+='<td style="background-color:black;" id="na">'
            board_str+="</tr>"
        board_str+="</table>"
        return board_str

    def game_over(self):
        print(self.placed_numbers)
        # if the position of the current queens placed on the board matches a valid solution, the function returns True
        if self.helper.check_solved(self.placed_numbers):
            return True
        return False

    def __str__(self):
        '''Human-formatted board'''
        # symbols_list = list(self.symbols.keys())

        board_str=""
        for i in range(self.size):
            for c in range(self.size):
                board_str+= f"{self.helper.board[i][c]}"
                if c < self.size-1: board_str+="|"
                else: board_str+="\n"
            if i < self.size-1: board_str+= "-"*((self.size-1)*3 + 2)+"\n"
        return board_str

if __name__ == "__main__":
    game = Towers()
