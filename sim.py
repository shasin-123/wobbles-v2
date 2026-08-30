import time
import tkinter as tk

#pid values
Kp = 35.0 #proportional
Ki = 7 #integral
Kd = 5 #derivative

#simulation starting point

starting_angle = 12.0
speedoffalling = 0.0
last_error = 0.0
dt = 0.02
integral = 0.0

steps = 500
errors = []
width = 800
height = 400
left = 60
right = 20
top = 20
bottom = 40
plot_width = width - left - right
plot_height = height - top - bottom
root = tk.Tk()
root.title("pid simualtor")
canvas = tk.Canvas(root, width=width, height=height, bg="white")
canvas.pack()
status = tk.Label(root, text="Step 0 Error 0.00")
status.pack()

def draw_graph():
    canvas.delete("plot")
    canvas.delete("axis")

   
    x0 = left
    y0 = height - bottom
    x1 = width - right
    y1 = top
    canvas.create_line(x0, y0, x1, y0, fill="black", width=2, tags="axis")
    canvas.create_line(x0, y0, x0, y1, fill="black", width=2, tags="axis")

   
    y_min = -40.0
    y_max = 40.0
    x_min = 0
    x_max = steps - 1
    y_span = y_max - y_min

  
    for tick in range(5):
        ty = y0 - tick / 4 * plot_height
        value = y_min + (4 - tick) / 4 * y_span
        canvas.create_line(x0 - 5, ty, x0 + 5, ty, fill="black", tags="axis")
        canvas.create_text(x0 - 10, ty, text=f"{value:.1f}", anchor="e", font=("Arial", 10), tags="axis")

   
    for tick in range(0, 6):
        step_index = int(tick / 5 * x_max)
        tx = x0 + step_index / x_max * plot_width
        canvas.create_line(tx, y0 - 5, tx, y0 + 5, fill="black", tags="axis")
        canvas.create_text(tx, y0 + 15, text=str(step_index), anchor="n", font=("Arial", 10), tags="axis")


    if len(errors) < 2:
        return
    for i in range(1, len(errors)):
        x1 = x0 + (i - 1) / x_max * plot_width
        x2 = x0 + i / x_max * plot_width
        y1 = y0 - ((errors[i - 1] - y_min) / y_span) * plot_height
        y2 = y0 - ((errors[i] - y_min) / y_span) * plot_height
        canvas.create_line(x1, y1, x2, y2, fill="blue", width=2, tags="plot")

        

print("starting now")

for step in range(500):

    error = 0.0 - starting_angle
    integral += error * dt
    derivative = (error - last_error) / dt
    motoroutput = (Kp * error) + (Ki * integral) + (Kd * derivative)
    last_error = error
    angularacceleration = (9.81 * starting_angle / 10.0) + (motoroutput * 0.1)
    speedoffalling += angularacceleration * dt
    starting_angle += speedoffalling * dt
    print(f">Angle: {starting_angle:.2f}")
    print(f">Motor power: {motoroutput:.2f}")

    errors.append(error)
    status.config(text=f"Step {step} Error {error:.2f}")
    draw_graph()
    root.update()
    time.sleep(dt)
root.mainloop()


 