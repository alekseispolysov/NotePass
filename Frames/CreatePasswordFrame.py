import tkinter as tk
from Encryption import Encryption
from Generator import StrongPasswordGenerator

# this frame is for creating password
class CreatePasswordFrame(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)

        self.app = app
        # input variables
        self.__name_var = tk.StringVar()
        self.__passw_var = tk.StringVar()

        # widgets
        self.__title_label = tk.Label(self, text="Create password", font=("Arial", 20))
        self.__name_label = tk.Label(self, text="Password name", font=("Arial", 12))
        self.__password_label = tk.Label(self, text="Password", font=("Arial", 12))

        self.__password_name_input = tk.Entry(self, width=40, textvariable=self.__name_var, font=('calibre', 10, 'normal'))
        self.__password_input = tk.Entry(self, width=40, textvariable=self.__passw_var, font=('calibre', 10, 'normal'))
        self.__create_password_button = tk.Button(self, text="Create password",
                                                command=lambda: self._create_password_action(),
                                                bg="green", foreground="white", activebackground="lightgreen",
                                                activeforeground="black")
        self.__generate_strong_password_button = tk.Button(self, text="Generate strong password",
                                        command=lambda: self._generate_strong_password_action(),
                                        bg="orange", fg="white", activebackground="lightgreen", activeforeground="black", border=1)
        self.__go_back_button = tk.Button(self, text="Go to dashboard",
                                        command=lambda: self._go_back_button_action(),
                                        bg="white", activebackground="lightgreen", activeforeground="black", border=1)
        self._place_widgets()

    def _place_widgets(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(5, weight=1)

        self.__title_label.grid(row=1, columnspan=3, column=0, sticky="s", padx=5, pady=5)
        self.__name_label.grid(row=2, column=0, padx=5, pady=5)
        self.__password_label.grid(row=3, column=0, padx=5, pady=5)
        self.__password_name_input.grid(row=2, column=1, columnspan=2, padx=5, pady=5)
        self.__password_input.grid(row=3, column=1, columnspan=2, padx=5, pady=5)
        self.__create_password_button.grid(row=4, column=2, padx=10, pady=10)
        self.__generate_strong_password_button.grid(row=4, column=1, padx=10, pady=10)
        self.__go_back_button.grid(row=4, column=0, padx=10, pady=10)

    # if fields are not empty, then we create password. Else we tell user the problem
    # we immediately take password and encrypt it. Then we sent it to database
    def _create_password_action(self):
        if self.__password_name_input.get() == "" or self.__password_input.get() == "":
            self.app.popup(self, "One of the fields is empty", "red")
        else:
            encrypted_password_name = Encryption.encrypt(self.app.auth.key, self.__password_name_input.get())
            encrypted_password = Encryption.encrypt(self.app.auth.key, self.__password_input.get())
            user_id = self.app.auth.user_id
            self.app.database_manager.create_password(encrypted_password_name, encrypted_password, user_id)
            self.app.show_frame('dashboard')

    def _go_back_button_action(self):
        self.app.show_frame('dashboard')

    # this function generates new strong password, when the button is pressed
    def _generate_strong_password_action(self):
        self.__password_input.delete(0, tk.END)
        self.__password_input.insert(0, StrongPasswordGenerator.generate_strong_password())

    def update_frame(self):
        self.__password_name_input.delete(0, tk.END)
        self.__password_input.delete(0, tk.END)