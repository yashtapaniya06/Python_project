                                                                                                                     # With UI

import tkinter as tk
from tkinter import messagebox

class TodoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List")
        self.root.geometry("400x500")
        self.root.configure(bg="#f5f5f5")

        self.tasks = []

        # Title
        tk.Label(root, text="My To-Do List", font=("Arial", 18, "bold"), bg="#f5f5f5", fg="#ff0000").pack(pady=10)

        # Entry box
        self.task_entry = tk.Entry(root, font=("Arial", 12))
        self.task_entry.pack(pady=10, padx=20, fill="x")

        # Add button
        tk.Button(root, text="Add Task", command=self.add_task, bg="#FF0000", fg="#f5f5f5").pack(pady=5)

        # Listbox
        self.listbox = tk.Listbox(root, font=("Arial", 12))
        self.listbox.pack(pady=10, padx=20, fill="both", expand=True)

        # Buttons frame
        btn_frame = tk.Frame(root, bg="#f5f5f5")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Delete", command=self.delete_task, bg="red", fg="white").grid(row=0, column=0, padx=10)
        tk.Button(btn_frame, text="Complete", command=self.complete_task, bg="blue", fg="white").grid(row=0, column=1, padx=10)

    # Add Task
    def add_task(self):
        task = self.task_entry.get()
        if task == "":
            messagebox.showwarning("Warning!", "Please Enter any task.")
        else:
            self.tasks.append({"title ":task, "done ": False})
            self.update_list()
            self.task_entry.delete(0, tk.END)
            
    # Delete Task
    def delete_task(self):
        try:
            index = self.listbox.curselection()[0]
            confirm = messagebox.askyesno("Confirm", "Delete this task?")
            if confirm:
                self.tasks.pop(index)
                self.update_list()
        except:
            messagebox.showwarning("Warning", "Select a task!")

    # Mark Complete
    def complete_task(self):
        try:
            index = self.listbox.curselection()[0]
            self.tasks[index]["done"] = True
            self.update_list()
        except:
            messagebox.showwarning("Warning", "Select a task!")

    # Update Listbox
    def update_list(self):
        self.listbox.delete(0, tk.END)
        for task in self.tasks:
            if task["done"]:
                self.listbox.insert(tk.END, f"✅ {task['title']}")
            else:
                self.listbox.insert(tk.END, f"❌ {task['title']}")

# Run app
root = tk.Tk()
app = TodoApp(root)
root.mainloop()





                                                                                                                  # Without UI

# tasks = []

# def show_menu():
#     print("\n --------------------------------TASK MENU:----------------------------------")
#     print("\n 1. Add task:")
#     print("\n 2. View task:")
#     print("\n 3. Mark task as Done:")
#     print("\n 4. Complition stuats:")
#     print("\n 5. Delete task:")
#     print("\n 6. Exit:")
    
# def add_task():
#     print("\nEnter a Task:")
#     task = input()
#     tasks.append({"task" : task , "done" : False})
#     print("\nTask added succesfully!")
    
# def view_task():
#     if tasks ==[]:
#         print("No task yet!")
#         return
#     print("\n Your tasks:")
#     for i,task in enumerate(tasks, start=1):
#         print(f"{i} - {task}")
    
# def mark_done():
#     view_task()
#     try:
#         showtask = (int(input("Enter a tasknumber for mark as done:  "))) -1
#         if 0 <= showtask <  len(tasks):
#             tasks[showtask]["done"] = True
#             print("Mark as done✅")
#         else:
#             print("\nPlease enter a valid number!")
#     except ValueError:
#         print("\nPlease enter valid number.")
        
# def status():
#     if not tasks:
#         print("No tasks available.")
#         return

#     for i, task in enumerate(tasks, start=1):
#         if task["done"] == False:
#             print(f"{i}. {task['task']} ❌\n")
#         else:
#             print(f"{i}. {task['task']} ✅\n")
        
# def delete_task():
#     if not tasks:
#         print("No tasks to delete!")
#         return
#     status()

#     try:
#         delindex = int(input("Enter task number to delete: ")) - 1
#         if 0 <= delindex < len(tasks):
#             confirm = input("Are you sure you want to delete this task? (y/n): ")
#             if confirm.lower() == 'y':
#                 removed_task = tasks.pop(delindex)
#                 print(f"✅ Deleted task: {removed_task}")
#             else:
#                 print("❌ Task not deleted.")
#         else:
#             print("❌ Enter a valid number!")

    # except ValueError:
    #     print("❌ Please enter a valid number.")

# while True:
#     show_menu()
#     choise = (int(input("Enter a choise out of 1-6: ")))
    
#     if choise == 1:
#         add_task()
#     elif choise == 2:
#         view_task()
#     elif choise == 3:
#         mark_done()
#     elif choise == 4:
#         status()
#     elif choise == 5:
#         delete_task()
#     elif choise == 6:
#         print("EXIT.")
#         break
#     else:
#         print("Invalid choise, Try again")