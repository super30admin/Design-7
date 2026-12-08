from collections import deque

class SnakeGame:

    def __init__(self, width: int, height: int, food: List[List[int]]):
        self.width = width
        self.height = height
        self.food = food
        self.food_index = 0

        # Store the snake from head to tail
        self.snake = deque([(0, 0)])
        self.occupied = {(0, 0)}

        self.directions = {
            "U": (-1, 0),
            "D": (1, 0),
            "L": (0, -1),
            "R": (0, 1)
        }

        self.game_over = False

    def move(self, direction: str) -> int:
        if self.game_over:
            return -1

        # Calculate where the new head will be
        dr, dc = self.directions[direction]
        row = self.snake[0][0] + dr
        col = self.snake[0][1] + dc

        # Check whether the new position is outside the grid
        if row < 0 or row >= self.height or col < 0 or col >= self.width:
            self.game_over = True
            return -1

        new_head = (row, col)

        # Check whether the snake is eating the next food
        eating = (
            self.food_index < len(self.food) and
            [row, col] == self.food[self.food_index]
        )

        # The tail can move away, so entering its current cell is allowed
        if new_head in self.occupied:
            if eating or new_head != self.snake[-1]:
                self.game_over = True
                return -1

        # If there is no food, remove the tail before adding the new head
        if not eating:
            tail = self.snake.pop()
            self.occupied.remove(tail)

        # Add the new head to the snake
        self.snake.appendleft(new_head)
        self.occupied.add(new_head)

        if eating:
            self.food_index += 1

        return len(self.snake) - 1

# Time Complexity: O(1) average per move - Deque and set operations are O(1).
# Space Complexity: O(L + F) - L is snake length and F is food list size.

# The snake starts at the top-left corner of the grid. Every time we move:
# - The snake moves one cell in the given direction.
# - If it eats food, its length increases by one.
# - If it hits a wall or its own body, the game ends.
# 1. Deque: Stores the snake's body positions. The head is at the front and the tail is at the back.

# 2. Hash Set: Stores occupied cells so we can quickly check whether the snake hits itself.