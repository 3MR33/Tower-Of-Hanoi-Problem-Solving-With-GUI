import tkinter as tk
from tkinter import messagebox


def hanoi_solving(n, initial_peg, target_peg, helping_peg, counter, output):
    if n == 1:
        output.insert(tk.END, f"Move disk 1 from {initial_peg} to {target_peg}\n")
        counter[0] += 1
        return

    hanoi_solving(n - 1, initial_peg, helping_peg, target_peg, counter, output)
    
    output.insert(tk.END, f"Move disk {n} from {initial_peg} to {target_peg}\n")
    counter[0] += 1
    
    hanoi_solving(n - 1, helping_peg, target_peg, initial_peg, counter, output)



def run_project():
    try:
        n = int(entry.get())
        
        if n < 3:
            messagebox.showerror("Error", "Minimum number of disks is 3 To Enter The Game")
            return
        if n > 10:
            messagebox.showerror("Error", "Maximum number of disks is 10 To Protect Your Device From Damage")    
            return

        move_count = [0]

        output.delete(1.0, tk.END)

        hanoi_solving(n, 'A', 'C', 'B', move_count, output)
        
        output.insert(tk.END, f"\nTotal number of moves: {move_count[0]}\n")
        output.insert(tk.END, f"Expected moves (2^{n} - 1): {2**n - 1}\n")

        if move_count[0] == (2**n - 1):
            output.insert(tk.END, "Solution is correct ")
        else:
            output.insert(tk.END, "There is an error ")

        output.insert(tk.END, "\nProject Completed Successfully ")

    except ValueError:
        messagebox.showerror("Error", "Enter a valid number")


root = tk.Tk()
root.title("Tower of Hanoi Solver")
root.geometry("520x550")
root.configure(bg="#1e1e2f") 


title = tk.Label(root, text="Tower of Hanoi Solver",
                 bg="#1e1e2f", fg="#00ffcc",
                 font=("Arial", 16, "bold"))
title.pack(pady=10)


label = tk.Label(root, text="Enter number of disks:",
                 bg="#1e1e2f", fg="white",
                 font=("Arial", 12))
label.pack()


entry = tk.Entry(root,
                 font=("Arial", 12),
                 bg="#2e2e3e", fg="white",
                 insertbackground="white")
entry.pack(pady=5)


solve_btn = tk.Button(root,
                      text="Solve",
                      command=run_project,
                      bg="#00ffcc", fg="black",
                      font=("Arial", 12, "bold"))
solve_btn.pack(pady=10)


output = tk.Text(root,
                 height=22, width=58,
                 bg="#2e2e3e", fg="#00ffcc",
                 font=("Courier", 10))
output.pack(pady=10)

root.mainloop()