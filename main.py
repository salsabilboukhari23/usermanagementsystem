import tkinter as tk
from database import get_db
from gui import UserGUI

def main():
    root = tk.Tk()
    collection = get_db()
    app = UserGUI(root, collection)
    root.mainloop()

if __name__ == "__main__":
    main()