import customtkinter as ctk
import screens

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")

root = ctk.CTk()
root.title("To-Do List App")
root.geometry("860x660")
root.minsize(800, 580)

container = ctk.CTkFrame(root, fg_color="transparent")
container.pack(fill="both", expand=True)

screens.displayLoginScreen(container, root)

root.mainloop()
