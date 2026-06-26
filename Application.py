import tkinter as tk
import os
import ctypes

# fixing path to tkinter for python
base_path = r"C:\Users\Aleksei\AppData\Local\Programs\Python\Python313\tcl"
os.environ["TCL_LIBRARY"] = os.path.join(base_path, "tcl8.6")
os.environ["TK_LIBRARY"] = os.path.join(base_path, "tk8.6")

# import all frames
from Frames import *
from Authentication import Authentication
from Database import DatabaseManager

class Application:
    def __init__(self):
        # database manager
        self.__database_manager = DatabaseManager()

        # authentication manager
        self.__auth = Authentication(self.__database_manager)


        # window settings
        self.__root = tk.Tk()
        # making icon work in window and taskbar
        my_app_id = "notepass.app.v1"
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(my_app_id)
        self.__root.iconbitmap("NotePass.ico")

        # main window
        self.__root.title("NotePass")
        self.__root.geometry("700x400")

        # configuring window and main container to stretch full resolution
        self.__root.grid_rowconfigure(0, weight=1)
        self.__root.grid_columnconfigure(0, weight=1)
        self.__container = tk.Frame(self.__root)
        self.__container.grid(row=0, column=0, sticky="nsew")
        self.__container.grid_rowconfigure(0, weight=1)
        self.__container.grid_columnconfigure(0, weight=1)

        self.__frames = {}
        self._create_frames()

    def _create_frames(self):
        self.__frames["login"] = LoginFrame(self.__container, self)
        self.__frames["register"] = RegisterFrame(self.__container, self)
        self.__frames["dashboard"] = DashboardFrame(self.__container, self)
        self.__frames["acknowledge"] = AcknowledgeFrame(self.__container, self)
        self.__frames["edit_password"] = EditPasswordFrame(self.__container, self)
        self.__frames["edit_note"] = EditNotesFrame(self.__container, self)
        self.__frames["create_note"] = CreateNoteFrame(self.__container, self)
        self.__frames["create_password"] = CreatePasswordFrame(self.__container, self)
        self.__frames["change_user_password"] = ChangeUserPasswordFrame(self.__container, self)

        for frame in self.__frames.values():
            frame.grid(row=0, column=0, sticky="nsew")

        # showing first frame
        self.show_frame("login")

    # logic for showing frames. If show_frame called with specific parameter, then it executes that type of frames
    def show_frame(self, name, el_id=None, acknowledge=None):
        self.__frames[name].tkraise()
        if el_id is not None:
            self.__frames[name].update_frame(el_id)
        elif acknowledge is not None:
            self.__frames[name].update_frame(acknowledge)
        else:
            self.__frames[name].update_frame()

    @property
    def database_manager(self):
        return self.__database_manager

    @property
    def auth(self):
        return self.__auth

    # main loop
    def run(self):
        self.__root.mainloop()

    # function that creates alert window inside frame
    def popup(self, window, popup_text, color):
        message = tk.Label(
            window,
            text="",
            fg="white",
            bg="green",
            padx=10,
            pady=5
        )

        message.config(text=popup_text, bg=color)
        message.place(
            relx=0.5,
            y=10,
            anchor="n"
        )

        window.after(3000, message.place_forget)

    def get_database_manager(self):
        return self.__database_manager


if __name__ == "__main__":
    app = Application()
    app.run()