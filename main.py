import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk, ImageDraw

def open_project():
    filepath = filedialog.askopenfilename(title="Open Project")
    if filepath:
        try:
            with open(filepath, "r") as file:
                code_area.delete(1.0, tk.END)
                code_area.insert(tk.END, file.read())
            messagebox.showinfo("Project Opened", f"Project loaded from {filepath}")
        except Exception as e:
            messagebox.showerror("Error", f"Could not open project: {e}")

def save_project():
    filepath = filedialog.asksaveasfilename(title="Save Project", defaultextension=".asm")
    if filepath:
        try:
            with open(filepath, "w") as file:
                file.write(code_area.get(1.0, tk.END))
            messagebox.showinfo("Project Saved", f"Project saved to {filepath}")
        except Exception as e:
            messagebox.showerror("Error", f"Could not save project: {e}")

def execute_code():
    code = code_area.get(1.0, tk.END).strip()
    if code:
        output_area.delete(1.0, tk.END)
        output_area.insert(tk.END, "Simulated output for the code:\n\n" + code)
    else:
        output_area.delete(1.0, tk.END)
        output_area.insert(tk.END, "No code to execute.")


root = tk.Tk()
root.geometry("1200x700")
root.title("Assembly Code IDE")

try:
    icon_image = Image.open("assembly_compiler_icon.png")
    icon_photo = ImageTk.PhotoImage(icon_image)
    root.iconphoto(False, icon_photo)
except Exception as e:
    print(f"Error loading icon: {e}")

menu_bar = tk.Menu(root)

file_menu = tk.Menu(menu_bar, tearoff=0)
file_menu.add_command(label="Open Project", command=open_project)
file_menu.add_command(label="Save Project", command=save_project)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)
menu_bar.add_cascade(label="File", menu=file_menu)

root.config(menu=menu_bar)

main_frame = tk.Frame(root)
main_frame.pack(fill=tk.BOTH, expand=True)

code_frame = tk.Frame(main_frame, padx=20, pady=20)
code_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

code_area = tk.Text(code_frame, font=("Courier", 14))
code_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

output_frame = tk.Frame(main_frame, bg="black", height=200, pady=20)
output_frame.pack(side=tk.BOTTOM, fill=tk.BOTH)

output_container = tk.Frame(output_frame, bg="black")
output_container.pack(fill=tk.BOTH, expand=True)

output_area = tk.Text(output_container, font=("Courier", 14), height=10, bg="black", fg="white")
output_area.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)

def create_triangle_image(size, fill_color, outline_color):
    triangle = Image.new("RGBA", size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(triangle)
    points = [(0, 0), (size[0], size[1] // 2), (0, size[1])]
    draw.polygon(points, fill=fill_color, outline=outline_color)
    return ImageTk.PhotoImage(triangle)

default_triangle = create_triangle_image((15, 15), "black", "green")
active_triangle = create_triangle_image((15, 15), "green", "green")

def on_press(event):
    run_button.config(image=active_triangle)

def on_release(event):
    run_button.config(image=default_triangle)
    execute_code()

run_button = tk.Label(output_frame, image=default_triangle, bg="black")
run_button.place(relx=1.0, rely=0.0, anchor="ne", x=-30, y=-14.5)

run_button.bind("<ButtonPress-1>", on_press)
run_button.bind("<ButtonRelease-1>", on_release)

root.mainloop()
