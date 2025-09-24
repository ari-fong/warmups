import random
from color_formatting import format_str

"""Play a card game in the CLI that merges cards of the same number to a card double that number.

"""

def get_random_card_in_range(max_rank=5, cannot_match=0):
    card = random.randint(1, max_rank)
    while card == cannot_match:
        card = random.randint(1, max_rank)
    return card


class Board():
    def __init__(self, max_cards=8):
        self.max_cards = max_cards
        self.rows = [Row(max_cards) for _ in range(4)]
        self.last_move = None
        self.last_score = None
        self.max_spawn_rank = 5
        self.score = 0

    def new_cards(self, cards=None):
        self.update_max_rank()
        if cards is None:
            cards = [None for row in self.rows]
        for row, card in zip(self.rows, cards):
            row.new_card(self.max_spawn_rank, card_value=card)

    def update_max_rank(self):
        self.max_spawn_rank = max(self.max_spawn_rank, self.max_card_rank() - 2)

    def print_board(self):
        print()
        print(f"Score: {self.score}")
        board_strs = []
        for row in self.rows:
            board_strs.append(row.get_row_strs())
        for i in range(len(board_strs[0])):
            print(" ".join(row[i] for row in board_strs))

    def valid(self):
        return all(row.valid() for row in self.rows)

    @property
    def n_cards(self):
        return sum(row.n_cards for row in self.rows)

    def all_cards_unique(self):
        card_set = set()
        for row in self.rows:
            card_set.update(row.cards)
        return len(card_set) == self.n_cards

    def max_card_rank(self):
        return max(row.max_card_rank() for row in self.rows)

    def move_cards(self, row_from, row_to, card_count):
        # Save previous state
        self.last_move = [row.get_row_copy() for row in self.rows]
        self.last_score = self.score
        # Remove cards from row_from
        r_f = self.rows[row_from-1]
        if card_count > r_f.n_cards:
            print(f"Invalid move - too many cards to move out of row {row_from}!")
            return False
        cards = r_f.pop_cards(card_count)
        # Add cards to row_to
        r_t = self.rows[row_to-1]
        merge_score = r_t.add_cards(cards)
        # Check if there is a merge where they were placed
        if not merge_score:
            self.new_cards()
        self.score += merge_score
        return self.score

    def undo(self):
        self.rows = [row.get_row_copy() for row in self.last_move]
        self.score = self.last_score
        self.last_move = None
        self.last_score = None


class Row():
    def __init__(self, max_cards=8, max_rank=20):
        self.cards = []
        self.max_cards = max_cards
        self.max_rank = max_rank

    def new_card(self, max_spawn_rank, card_value=None):
        if card_value is None:
            card_above = self.get_card(0)
            card_value = get_random_card_in_range(max_spawn_rank, cannot_match=card_above)
        self.cards = [card_value] + self.cards

    def add_cards(self, cards):
        merge_score = 0
        merge_idx = self.n_cards
        self.cards += cards
        mergeable_neighbor = self.mergeable_neighbor(merge_idx)
        while mergeable_neighbor:
            merge_idx, merge_value = self.merge_cards(merge_idx, mergeable_neighbor)
            merge_score += merge_value
            if merge_idx < 0:
                break
            mergeable_neighbor = self.mergeable_neighbor(merge_idx)
        return merge_score

    def merge_cards(self, idx, neighbor):
        if neighbor == -1:
            idx -= 1
        self.cards[idx] += 1
        merge_value = 2 ** self.cards[idx]
        self.cards.pop(idx + 1)
        if self.cards[idx] > self.max_rank:
            self.cards.pop(idx)
            idx -= 1
        return idx, merge_value

    def mergeable_neighbor(self, idx):
        if idx-1 >= 0 and self.cards[idx] == self.cards[idx-1]:
            return -1
        if idx+1 < self.n_cards and self.cards[idx] == self.cards[idx+1]:
            return 1
        return 0

    def get_card(self, i):
        if i < len(self.cards):
            return self.cards[i]
        return 0

    def pop_cards(self, count):
        assert count <= self.n_cards
        cards = self.cards[-count:]
        self.cards = self.cards[:-count]
        return cards

    @property
    def n_cards(self):
        return len(self.cards)

    def max_card_rank(self):
        if self.cards:
            return max(self.cards)
        return 0

    def valid(self):
        return self.n_cards <= self.max_cards

    def get_row_strs(self):
        row_strs = []
        for i in range(self.max_cards):
            card = self.get_card(i)
            if card:
                card_str, style, fg, bg = get_card_str(card)
                row_strs.append(format_str("|      |", style=style, fg=fg, bg=bg))
                row_strs.append(format_str(card_str, style=style, fg=fg, bg=bg))
                row_strs.append(format_str("'------'", style=style, fg=fg, bg=bg))
            else:
                row_strs.extend(["        "]*3)
        return row_strs

    def get_row_copy(self):
        new_row = Row(max_cards=self.max_cards, max_rank=self.max_rank)
        new_row.add_cards(self.cards)
        return new_row

def get_card_str(card_rank):
    card_color_lookup = {
        0: ('k', 'w'),
        1: ('m', 'w'),
        2: ('b', 'w'),
        3: ('c', 'w'),
        4: ('g', 'w'),
        5: ('y', 'k'),
        6: ('r', 'w'),
        7: ('w', 'k'),
    }
    card_style_lookup = {
        0: 'n',
        1: 'b',
        2: 'b',
    }
    card_color_fg_lookup = {
        0: 'w',
        1: 'w',
        2: 'w',
        3: 'w',
        4: 'w',
        5: 'k',
        6: 'w',
        7: 'k',
    }
    card_str_lookup = {
        1:  "|   2  |",
        2:  "|   4  |",
        3:  "|   8  |",
        4:  "|  16  |",
        5:  "|  32  |",
        6:  "|  64  |",
        7:  "|  128 |",
        8:  "|  256 |",
        9:  "|  512 |",
        10: "| 1024 |",
        11: "| 2048 |",
        12: "| 4096 |",
        13: "| 8192 |",
        14: "|  16K |",
        15: "|  32K |",
        16: "|  64K |",
        17: "| 128K |",
        18: "| 256K |",
        19: "| 512K |",
        20: "|  1M  |",
    }
    bg, fg = card_color_lookup[(card_rank - 1) % 8]
    style = card_style_lookup[int(card_rank / 8)]
    return card_str_lookup.get(card_rank, "???"), style, fg, bg



def main_loop(board):
    while board.valid():
        valid_response = False
        while not valid_response:
            print(f"Enter your next move:")
            move = input().strip().lower()
            if move == "quit":
                print(f"Thank you for playing!")
                return True
            elif move == "undo":
                if board.last_move is None:
                    print(f"You can't undo more than once in a row!")
                else:
                    board.undo()
                    valid_response = True
            else:
                try:
                    move_params = [int(param) for param in list(move)]
                except ValueError:
                    print(f"All parameters in move must be integers!")
                    continue
                if len(move_params) != 3:
                    print(f"Please give a move in the format: <number of cards to move><column to move from><column to move to>")
                else:
                    card_count, row_from, row_to = move_params
                    board.move_cards(row_from, row_to, card_count)
                    valid_response = True

        while board.all_cards_unique():
            board.new_cards()
        board.print_board()

    print(f"You lost :(")


def run_tutorial(board):
    starting_card_rows = [[7, 3, 3, 4], [1, 2, 5, 5]]
    turn_data = {
        0: {
               "message": f"Hello! Welcome to 2048 solitaire. Enter 'quit' at any time to exit the tutorial.\n"\
                          f"To play, merge cards by putting two cards of the same value on top of one another.\n"\
                          f"To make a move, enter three numbers: the number of cards you would like to move from the top of a row,\n"\
                          f"the row you would like to move from, and the row you would like to move to.\n"\
                          f"For example, if you would like to move 1 card from column 2 to column 3, you would enter '123'. Try this move now!\n",
               "move": "123",
               "err_text": f"Please enter the move from the tutorial prompt: to move 1 card from column 2 to column 3, enter '123'.\n",
           },
        1: {
               "message": f"Great! Your score tracks your progress. Every new card you create by a merge adds directly to your score.\n"\
                          f"Let's make another move - this time, move 2 cards from column 3 to column 4 by entering '234'.\n",
               "move": "234",
               "err_text": f"Please enter the move from the tutorial prompt: to move 2 cards from column 3 to column 4, enter '234'.\n",
           },
        2: {
               "message": f"Uh oh! Because that move didn't merge anything, a new row of cards spawned in at the bottom!\n"\
                          f"Card columns can only be {board.max_cards} long or you'll die, so merge fast!\n"\
                          f"Luckily, you can undo your last move - just enter 'undo'!\n",
               "move": "undo",
               "err_text": f"Please enter the word 'undo' to roll back your last move.\n",
           },
        3: {
               "message": f"Now let's try this move again. This time, let's move 1 card from row 3 to row 4 instead by entering '134'.\n",
               "move": "134",
               "err_text": f"Please enter the move from the tutorial prompt: to move 1 card from column 3 to column 4, enter '134'.\n",
           },
    }
    closing_text = f"Nice combo! After your 16s merged to a 32, they were able to merge with the 32 below it.\n"\
                   f"This time, another row spawned in because there were no more possible merges available.\n"\
                   f"Keep on playing and see if you can merge two millions! Something exciting might happen! (Hint: they explode and disappear).\n"
    for starting_card_row in starting_card_rows:
        board.new_cards(cards=starting_card_row)
    for turn, data in turn_data.items():
        board.print_board()
        print(data["message"])
        response = input().lower().strip()
        while response != data["move"] and response != "quit":
            print(data["err_text"])
            response = input().lower().strip()
        if response == "quit":
            print(f"Goodbye!")
            return True
        elif response == "undo":
            board.undo()
        else:
            move_params = [int(param) for param in list(response)]
            card_count, row_from, row_to = move_params
            board.move_cards(row_from, row_to, card_count)

        while board.all_cards_unique():
            board.new_cards()
    board.print_board()
    print(closing_text)


if __name__ == "__main__":
    board = Board()
    print(f"Welcome to 2048 Solitaire! Would you like to view the tutorial?")
    valid_response = False
    while not valid_response:
        view_tutorial = input().lower().strip()
        if view_tutorial == "y" or view_tutorial == "yes":
            run_tutorial(board)
            valid_response = True
        elif view_tutorial == "n" or view_tutorial == "no":
            while board.all_cards_unique():
                board.new_cards()
            board.print_board()
            valid_response = True
        else:
            print(f"Please enter yes (y) or no (n). Would you like to view the tutorial?")
    main_loop(board)

