import turtle

def draw_pythagoras_tree(t, order, size):
    if order == 0:
        # Базовий випадок: малюємо квадрат
        for _ in range(4):
            t.forward(size)
            t.left(90)
        return

    # Малюємо основний квадрат
    for _ in range(4):
        t.forward(size)
        t.left(90)
    
    t.forward(size)
    t.left(45)
    
    # Рекурсивний виклик для лівої гілки
    new_size = size / (2 ** 0.5)
    draw_pythagoras_tree(t, order - 1, new_size)
    
    t.right(90)
    t.forward(new_size)
    t.left(45)
    
    # Рекурсивний виклик для правої гілки
    draw_pythagoras_tree(t, order - 1, new_size)
    
    # Повернення до початкової позиції
    t.right(45)
    t.backward(new_size)
    t.left(45)
    t.backward(size)

def main():
    order = int(input("Введіть рівень рекурсії (наприклад, 5-8): "))
    
    screen = turtle.Screen()
    screen.setup(800, 600)
    t = turtle.Turtle()
    t.speed(0)  # Найвища швидкість малювання
    t.left(90)  # Повертаємо вгору
    t.up()
    t.goto(0, -250)
    t.down()
    
    draw_pythagoras_tree(t, order, 100)
    
    screen.mainloop()

if __name__ == "__main__":
    main()