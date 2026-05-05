class SnakeGame:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.snake = [(0, 0)]
        self.food = (width // 2, height // 2)
        self.direction = 'right'

    def update(self):
        head = self.snake[-1]
        if self.direction == 'right':
            new_head = (head[0] + 1, head[1])
        elif self.direction == 'left':
            new_head = (head[0] - 1, head[1])
        elif self.direction == 'up':
            new_head = (head[0], head[1] - 1)
        elif self.direction == 'down':
            new_head = (head[0], head[1] + 1)

        self.snake.append(new_head)

        if self.snake[-1] == self.food:
            self.food = (self.width // 2, self.height // 2)
        else:
            self.snake.pop(0)

        if (self.snake[-1][0] < 0 or self.snake[-1][0] >= self.width or 
            self.snake[-1][1] < 0 or self.snake[-1][1] >= self.height or 
            self.snake[-1] in self.snake[:-1]):
            return False
        return True

    def change_direction(self, direction):
        if direction == 'right' and self.direction != 'left':
            self.direction = 'right'
        elif direction == 'left' and self.direction != 'right':
            self.direction = 'left'
        elif direction == 'up' and self.direction != 'down':
            self.direction = 'up'
        elif direction == 'down' and self.direction != 'up':
            self.direction = 'down'

    def get_state(self):
        return self.snake, self.food

def main():
    game = SnakeGame(20, 20)
    while True:
        game.update()
        print(game.get_state())
        command = input("Enter direction (right, left, up, down): ")
        game.change_direction(command)

if __name__ == "__main__":
    main()