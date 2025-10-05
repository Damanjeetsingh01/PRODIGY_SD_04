import tkinter as tk
from tkinter import messagebox


class SudokuGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Solver")
        self.root.geometry("500x550")
        self.entries = {}
        self.create_grid()
        self.create_buttons()

    def create_grid(self):
        main_frame = tk.Frame(self.root, bd=2, relief="solid")
        main_frame.pack(pady=10, padx=10)

        sub_grids = [[tk.Frame(main_frame, bd=1, relief="solid") for _ in range(3)] for _ in range(3)]
        for r in range(3):
            for c in range(3):
                sub_grids[r][c].grid(row=r, column=c)

        for r in range(9):
            for c in range(9):
                sub_grid_r, sub_grid_c = r // 3, c // 3
                cell = tk.Entry(sub_grids[sub_grid_r][sub_grid_c], width=3,
                                font=("Helvetica", 18, "bold"), justify='center',
                                relief="solid", bd=1)
                cell.grid(row=r % 3, column=c % 3, ipady=5)
                self.entries[(r, c)] = cell

    def create_buttons(self):
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)

        solve_btn = tk.Button(button_frame, text="Solve", command=self.solve_sudoku_gui,
                              font=("Helvetica", 14), bg="#4CAF50", fg="white")
        solve_btn.pack(side="left", padx=10)

        clear_btn = tk.Button(button_frame, text="Clear", command=self.clear_grid,
                              font=("Helvetica", 14), bg="#f44336", fg="white")
        clear_btn.pack(side="left", padx=10)

    def clear_grid(self):
        for r in range(9):
            for c in range(9):
                self.entries[(r, c)].delete(0, tk.END)

    def solve_sudoku_gui(self):
        grid = self.get_grid_from_entries()
        if grid is None:
            return

        if not self.is_valid_board(grid):
            messagebox.showerror("Invalid Puzzle",
                                 "The initial puzzle violates Sudoku rules (duplicate numbers found).")
            return

        if self.solve(grid):
            self.update_gui_with_solution(grid)
        else:
            messagebox.showinfo("Sudoku Solver", "No solution exists for this puzzle.")

    def get_grid_from_entries(self):
        grid = [[0 for _ in range(9)] for _ in range(9)]
        try:
            for r in range(9):
                for c in range(9):
                    val = self.entries[(r, c)].get()
                    if val == "":
                        grid[r][c] = 0
                    else:
                        num = int(val)
                        if 0 <= num <= 9:
                            grid[r][c] = num
                        else:
                            raise ValueError
            return grid
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter numbers between 0 and 9.")
            return None

    def update_gui_with_solution(self, grid):
        for r in range(9):
            for c in range(9):
                self.entries[(r, c)].delete(0, tk.END)
                self.entries[(r, c)].insert(0, str(grid[r][c]))

    # --- Sudoku Solver Logic ---

    def find_empty(self, grid):
        for r in range(9):
            for c in range(9):
                if grid[r][c] == 0:
                    return (r, c)
        return None

    def is_safe_to_place(self, grid, num, pos):
        row, col = pos
        # Check row
        for c in range(9):
            if grid[row][c] == num:
                return False
        # Check column
        for r in range(9):
            if grid[r][col] == num:
                return False
        # Check 3x3 box
        box_r_start, box_c_start = row // 3 * 3, col // 3 * 3
        for r in range(box_r_start, box_r_start + 3):
            for c in range(box_c_start, box_c_start + 3):
                if grid[r][c] == num:
                    return False
        return True

    # ✅ NEW and CORRECTED validation function
    def is_valid_board(self, grid):
        """Checks the entire board for any rule violations (duplicates)."""
        # Check rows for duplicates
        for r in range(9):
            seen = set()
            for c in range(9):
                num = grid[r][c]
                if num != 0:
                    if num in seen: return False
                    seen.add(num)

        # Check columns for duplicates
        for c in range(9):
            seen = set()
            for r in range(9):
                num = grid[r][c]
                if num != 0:
                    if num in seen: return False
                    seen.add(num)

        # Check 3x3 boxes for duplicates
        for box_r_start in range(0, 9, 3):
            for box_c_start in range(0, 9, 3):
                seen = set()
                for r in range(box_r_start, box_r_start + 3):
                    for c in range(box_c_start, box_c_start + 3):
                        num = grid[r][c]
                        if num != 0:
                            if num in seen: return False
                            seen.add(num)
        return True

    def solve(self, grid):
        empty_pos = self.find_empty(grid)
        if not empty_pos:
            return True

        row, col = empty_pos
        for num in range(1, 10):
            if self.is_safe_to_place(grid, num, (row, col)):
                grid[row][col] = num
                if self.solve(grid):
                    return True
                grid[row][col] = 0
        return False


if __name__ == "__main__":
    root = tk.Tk()
    app = SudokuGUI(root)
    # I also renamed the is_safe function to is_safe_to_place for clarity
    app.is_safe = app.is_safe_to_place
    root.mainloop()