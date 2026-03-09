import tkinter as tk
from tkinter import scrolledtext
import threading
import psutil
import time
import math
import socket
import friday_v2

# ---------------- WINDOW ----------------

root = tk.Tk()
root.title("F.R.I.D.A.Y SYSTEM")
root.geometry("1100x800")
root.configure(bg="#02060f")


# ---------------- CHAT LOG ----------------

def log_message(sender, message):
    chat_box.config(state=tk.NORMAL)
    chat_box.insert(tk.END, f"{sender}: {message}\n")
    chat_box.config(state=tk.DISABLED)
    chat_box.yview(tk.END)


# ---------------- FRIDAY CONTROL ----------------

def start_friday():
    status_label.config(text="FRIDAY ONLINE")
    log_message("SYSTEM", "Starting FRIDAY")
    threading.Thread(target=friday_v2.main).start()


def sleep_friday():
    status_label.config(text="SLEEP MODE")
    log_message("SYSTEM", "FRIDAY sleeping")


def shutdown_friday():
    log_message("SYSTEM", "GUI shutdown")
    root.after(500, root.destroy)


# ---------------- CLOCK ----------------

def update_clock():
    clock_label.config(text=time.strftime("%H:%M:%S"))
    root.after(1000, update_clock)


# ---------------- SYSTEM STATS ----------------

def update_stats():

    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage("/").percent

    cpu_label.config(text=f"CPU {cpu}%")
    ram_label.config(text=f"RAM {ram}%")
    disk_label.config(text=f"DISK {disk}%")

    root.after(1000, update_stats)


# ---------------- ARC REACTOR ----------------

angle = 0

def animate_reactor():

    global angle

    reactor_canvas.delete("ring")

    cx = 250
    cy = 250

    for i in range(12):

        start = angle + (i*30)

        reactor_canvas.create_arc(
            cx-200, cy-200,
            cx+200, cy+200,
            start=start,
            extent=20,
            outline="#00eaff",
            width=2,
            style="arc",
            tags="ring"
        )

    for i in range(6):

        start = -angle + (i*60)

        reactor_canvas.create_arc(
            cx-140, cy-140,
            cx+140, cy+140,
            start=start,
            extent=35,
            outline="#0088ff",
            width=3,
            style="arc",
            tags="ring"
        )

    angle += 2

    root.after(40, animate_reactor)


# ---------------- GRID SCANNER ----------------

scan_line = 0

def animate_scan():

    global scan_line

    hud_canvas.delete("scan")

    hud_canvas.create_line(
        0,
        scan_line,
        250,
        scan_line,
        fill="#00eaff",
        width=2,
        tags="scan"
    )

    scan_line += 3

    if scan_line > 200:
        scan_line = 0

    root.after(40, animate_scan)


# ---------------- TITLE ----------------

title = tk.Label(
    root,
    text="F.R.I.D.A.Y AI CORE",
    fg="#00eaff",
    bg="#02060f",
    font=("Orbitron",24)
)

title.pack(pady=10)


# ---------------- CLOCK ----------------

clock_label = tk.Label(
    root,
    text="00:00:00",
    fg="#00eaff",
    bg="#02060f",
    font=("Orbitron",16)
)

clock_label.pack()


# ---------------- MAIN FRAME ----------------

main_frame = tk.Frame(root,bg="#02060f")
main_frame.pack(pady=10)


# ---------------- LEFT HUD ----------------

left_panel = tk.Frame(main_frame,bg="#02060f")
left_panel.grid(row=0,column=0,padx=20)

hud_canvas = tk.Canvas(
    left_panel,
    width=250,
    height=200,
    bg="#02060f",
    highlightthickness=1,
    highlightbackground="#00eaff"
)

hud_canvas.pack()


device_label = tk.Label(
    left_panel,
    text=socket.gethostname(),
    fg="#00eaff",
    bg="#02060f",
    font=("Orbitron",12)
)

device_label.pack(pady=10)


# ---------------- ARC REACTOR ----------------

reactor_canvas = tk.Canvas(
    main_frame,
    width=500,
    height=500,
    bg="#02060f",
    highlightthickness=0
)

reactor_canvas.grid(row=0,column=1)

reactor_canvas.create_oval(
    230,230,270,270,
    fill="#00eaff",
    outline=""
)


# ---------------- RIGHT HUD ----------------

right_panel = tk.Frame(main_frame,bg="#02060f")
right_panel.grid(row=0,column=2,padx=20)

cpu_label = tk.Label(
    right_panel,
    text="CPU 0%",
    fg="#00eaff",
    bg="#02060f",
    font=("Orbitron",12)
)

cpu_label.pack(pady=10)

ram_label = tk.Label(
    right_panel,
    text="RAM 0%",
    fg="#00eaff",
    bg="#02060f",
    font=("Orbitron",12)
)

ram_label.pack(pady=10)

disk_label = tk.Label(
    right_panel,
    text="DISK 0%",
    fg="#00eaff",
    bg="#02060f",
    font=("Orbitron",12)
)

disk_label.pack(pady=10)


# ---------------- STATUS ----------------

status_label = tk.Label(
    root,
    text="STANDBY",
    fg="#00eaff",
    bg="#02060f",
    font=("Orbitron",14)
)

status_label.pack(pady=10)


# ---------------- CHAT TERMINAL ----------------

chat_box = scrolledtext.ScrolledText(
    root,
    height=10,
    width=120,
    bg="#061224",
    fg="#00eaff",
    insertbackground="#00eaff",
    font=("Consolas",10)
)

chat_box.pack(pady=10)
chat_box.config(state=tk.DISABLED)


# ---------------- BUTTONS ----------------

button_frame = tk.Frame(root,bg="#02060f")
button_frame.pack(pady=15)


start_btn = tk.Button(
    button_frame,
    text="START",
    width=12,
    bg="#00eaff",
    fg="#02060f",
    command=start_friday
)

start_btn.grid(row=0,column=0,padx=15)


sleep_btn = tk.Button(
    button_frame,
    text="SLEEP",
    width=12,
    bg="#00eaff",
    fg="#02060f",
    command=sleep_friday
)

sleep_btn.grid(row=0,column=1,padx=15)


shutdown_btn = tk.Button(
    button_frame,
    text="SHUTDOWN",
    width=12,
    bg="#ff3c3c",
    fg="white",
    command=shutdown_friday
)

shutdown_btn.grid(row=0,column=2,padx=15)


# ---------------- START ANIMATIONS ----------------

animate_reactor()
animate_scan()
update_clock()
update_stats()

root.mainloop()