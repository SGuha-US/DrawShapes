import turtle

# Initialize the turtle once at the start
t = turtle.Turtle()
screen = turtle.Screen()
screen.title("Shape Drawer Menu")

def draw_star():
    t.reset() 
    for _ in range(5):
        t.forward(120)
        t.right(144) 

def draw_square():
    t.reset()
    for _ in range(4):
        t.forward(100)
        t.right(90)

def draw_triangle():
    t.reset()
    for _ in range(3):
        t.forward(100)
        t.left(120)

def draw_rectangle():
    t.reset()
    for _ in range(2):
        t.forward(150)
        t.right(90)
        t.forward(80)
        t.right(90)

def draw_box_with_boundaries():
    t.reset()
    for _ in range(4):
        t.forward(50)
        t.up()
        t.forward(20)
        t.left(90)
        t.forward(20)
        t.down()

def draw_circle():
    t.reset()
    # 50 is the radius (the distance from the center to the edge)
    t.circle(50)

while True:
    print("\n--- Choose a Shape ---")
    print("1. Star\n2. Square\n3. Triangle\n4. Rectangle\n5. Box with Boundaries\n6. Circle\n7. Exit")
    
    choice = input("Enter choice (1-7): ")

    if choice == '1':
        draw_star()
    elif choice == '2':
        draw_square()
    elif choice == '3':
        draw_triangle()
    elif choice == '4':
        draw_rectangle()
    elif choice == '5':
        draw_box_with_boundaries()
    elif choice == '6':
        draw_circle()
    elif choice == '7':
        print("Exiting...")
        turtle.bye()
        break
    else:
        print("Wrong Choice! Try Again.")

try:
    turtle.done()
except:
    pass
