import random    # to generate random food positions
import curses    

screen = curses.initscr()      # create the main screen
curses.noecho()                
curses.curs_set(0)             # hide the cursor ---> hide mouse

# get the screen size: (height, width)
Screen_heigth, Screen_width = screen.getmaxyx()


window = curses.newwin(Screen_heigth, Screen_width, 0, 0)
window.keypad(True)  # get boolean , return none    
window.timeout(100)  # time delay 

# initial position of the snake
snake_y = Screen_heigth // 2
snake_x = Screen_width // 4

# snake body: 
snake = [
    [snake_y, snake_x],        # head
    [snake_y, snake_x - 1],    # body
    [snake_y, snake_x - 2]     # tail
]

# draw the snake for the first time
for part in snake:
    window.addch(part[0], part[1], curses.ACS_CKBOARD)

# create and draw the first food
food = [Screen_heigth // 2, Screen_width // 2]
window.addch(food[0], food[1], curses.ACS_BULLET)

# initial direction
key = curses.KEY_RIGHT

while True:
    next_key = window.getch()  # returns -1 if no key is pressed
     # by short hand if
    key = key if next_key == -1 else next_key

    # 1) calculate the new head position
    new_head = [snake[0][0], snake[0][1]]

    if key == curses.KEY_DOWN:
        new_head[0] += 1
    if key == curses.KEY_UP:
        new_head[0] -= 1
    if key == curses.KEY_RIGHT:
        new_head[1] += 1
    if key == curses.KEY_LEFT:
        new_head[1] -= 1

    snake.insert(0, new_head)  

    # check if the snake ate the food
    if snake[0] == food:
        food = None            # remove the eaten food
        while food is None:    # generate new food outside the snake
            new_food = [
                random.randint(1, Screen_heigth - 1),
                random.randint(1, Screen_width - 1)
            ]
              # by short hand if
            food = new_food if new_food not in snake else None
        window.addch(food[0], food[1], curses.ACS_BULLET)
    else:
        tail = snake.pop()     
        window.addch(tail[0], tail[1], " ")

    # 3) check collision with the walls or itself
    if (snake[0][0] in [0, Screen_heigth - 1]
            or snake[0][1] in [0, Screen_width - 1]
            or snake[0] in snake[1:]):
        curses.endwin()        # close the window
        print("Game Over! Length:", len(snake))
        quit()                 # exit the program

    # 4) draw the new head
    window.addch(snake[0][0], snake[0][1], curses.ACS_CKBOARD)


