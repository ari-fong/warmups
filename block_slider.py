import random

class Board:
    def __init__(self, board_width=8, board_height=10, starting_chance_of_block=0.5, starting_block_size_average=2.0):
        self.board_width = board_width
        self.board_height = board_height
        self.chance_of_block = starting_chance_of_block
        self.block_size_average = starting_block_size_average
        self.board = [[None] * board_height] * board_width
        self.block_index = self.gen_block_index()
        self.blocks = {}

    def gen_block_index(self):
        index = 0
        while True:
            yield index
            index += 1

    def add_row(self):
        top_row = self.board[0]
        if not self.row_empty(top_row):
            self.end_game()
        else:
            # Move all the rows up and add a new one
            self.board = self.board[1:]
            self.board.append(self.get_block_row())
            self.drop_blocks()

    def drop_blocks(self):
        # Start with the second to bottom row and work upwards.
        # Look at each block and check if all spaces below it are empty, then drop it.
        # For example:
        # | [ ] []
        #  |  [  ]
        # would turn into
        #   [ ] []
        # ||  [  ]
        # and
        #    [ ][]
        # []    []
        # would turn into
        #       []
        # [] [ ][]
        for row_index in range(self.board_height - 2, -1, -1):
            print(f"Checking row {row_index} for drops")
            row = self.board[row_index]
            i = 0
            while i < self.board_width:
                block_id = row[i]
                if block_id is not None:
                    block = self.blocks[block_id]
                    if self.can_drop(block):
                        self.drop_block(block)

    def can_drop(self, block):
        pass

    def drop_block(self, block):
        pass

    def check_gap(self, row_index, gap_start, gap_end):
        row = self.board[row_index]
        # Find the blocks within this gap.
        i = gap_start
        blocks = []
        falling_blocks = []
        while i <= gap_end:
            block_id = row[i]
            if block_id is not None:
                block = self.blocks[block_id]
                blocks.append(block)
                i = block.end + 1
            else:
                i += 1
        for block in blocks:
            if block.start >= gap_start and block.end <= gap_end:
                falling_blocks.append(block)
            else:
                if block.start < gap_start:
                    gap_start = block.end + 1
                if block.end > gap_end:
                    gap_end = block.start - 1
        return falling_blocks, gap_start, gap_end

    def find_gap(self, row_index, location):
        row = self.board[row_index]
        assert row[location] is None
        gap_start = location
        gap_end = location
        while gap_start > 0 and row[gap_start - 1] is None:
            gap_start -= 1
        while gap_end < self.board_width - 1 and row[gap_end + 1] is None:
            gap_end += 1
        return gap_start, gap_end

    def get_blocks_in_range(self, row_index, start, end)
        row = self.board[row_index]
        i = start
        blocks = []
        while i <= end:
            if row[i] is not None:
                block = self.blocks[row[i]]
                blocks.append(block)
                i = block.end + 1
            else:
                i += 1
        return blocks

    def increase_difficulty(self):
        pass

    def __repr__(self):
        print(self.board)
        board_repr = ""
        for row in self.board:
            i = 0
            while i < self.board_width:
                block_id = row[i]
                if block_id is None:
                    board_repr += " "
                    i += 1
                else:
                    # New block to print
                    block = self.blocks[block_id]
                    board_repr += block.__repr__()
                    i += block.size
            board_repr += "\n"
        return board_repr

    def get_block_row(self):
        # How do we want to do this? Random locations? Left to right?
        i = 0
        blocks = []
        while i < self.board_width:
            add_block = random.random() > self.chance_of_block
            if add_block:
                max_block_size = board_width - i
                new_block_size = self.get_block(max_block_size)
                block_id = next(self.block_id)
                block = Block(block_id, new_block_size, i)
                self.blocks[block_id] = block
                blocks.append(block_id)
                for _ in range(block.size - 1):
                    blocks.append(block_id)
                i += block.size
            else:
                blocks.append(None)
                i += 1
        return blocks

    def move_block(self, block_id, row_id, new_location):
        row = self.board[row_id]
        block = self.blocks[block_id]
        # Check if move is valid
        if self.valid_move(block_id, row_id, new_location):
            if new_location > block.start:
                old_location = block.start
            else:
                old_location = block.end
            block.move(new_location)
            self.print_board()
            self.drop_blocks()
        else:
            return False

    def get_block(self, max_block_size):
        if max_block_size >= 3:
            return 3
        else:
            return 1

    def row_empty(self, row):
        for value in row:
            if value is not None:
                return False
        return True

    def row_full(self, row_index):
        row = self.board[row_index]
        for value in row:
            if value is None:
                return False
        return True


class Block:
    def __init__(self, size, x_location):
        self.size = size
        self.start = x_location

    @property
    def end(self):
        return self.start + self.size - 1

    def move(self, x_location):
        self.start = x_location

    def __repr__(self):
        if self.size == 1:
            return "|"
        else:
            return "[" + " " * (self.size - 2) + "]"




board = Board()
print(board)
board.add_row()
print(board)
board.add_row()
print(board)
board.add_row()

