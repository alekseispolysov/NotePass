import tkinter as tk

# Registration panel
class RegisterFrame(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)

        self.app = app
        self.database_manager = app.get_database_manager()

        # variables
        self.__checkbox_var = tk.BooleanVar()
        self.__name_var = tk.StringVar()
        self.__password_var_first = tk.StringVar()
        self.__password_var_second = tk.StringVar()

        # widgets
        # check box
        self.__checkbox = tk.Checkbutton(
            self,
            text="Show password",
            variable=self.__checkbox_var,
            command=self._checkbox_changed_action
        )

        # main widgets
        self.__title_label = tk.Label(self, text="Welcome to NotePass!", font=("Arial", 20))
        self.__login_label = tk.Label(self, text="Register", font=("Arial", 15))
        self.__name_label = tk.Label(self, text="Username", font=("Arial", 12))
        self.__password_label = tk.Label(self, text="Password", font=("Arial", 12))
        self.__password_repeat_label = tk.Label(self, text="Repeat password", font=("Arial", 12))

        self.__username_input = tk.Entry(self, width=40, textvariable=self.__name_var, font=('calibre', 10, 'normal'))
        self.__password_input_first = tk.Entry(self, width=40, textvariable=self.__password_var_first, show="*",
                                               font=('calibre', 10, 'normal'))
        self.__password_input_second = tk.Entry(self, width=40, textvariable=self.__password_var_second, show="*",
                                                font=('calibre', 10, 'normal'))
        self.__login_button_button = tk.Button(self, text="Login",
                                               command=lambda: self._login_button_action(),
                                               bg="darkblue", foreground="white", activebackground="lightgreen",
                                               activeforeground="black")

        self.__register_button = tk.Button(self, text="Register",
                                           command=lambda: self._register_button_action(),
                                           bg="orange", fg="white", activebackground="lightgreen",
                                           activeforeground="black", border=1)
        self._place_widgets()

    # placing all widgets in grid
    def _place_widgets(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(7, weight=1)

        self.__title_label.grid(row=1, columnspan=3, column=0, padx=10, pady=10)
        self.__login_label.grid(row=2, columnspan=3, column=0, sticky="s", padx=5, pady=5)
        self.__name_label.grid(row=3, column=0, padx=5, pady=5)
        self.__password_label.grid(row=4, column=0, padx=5, pady=5)
        self.__password_repeat_label.grid(row=5, column=0, padx=5, pady=5)
        self.__username_input.grid(row=3, column=1, columnspan=2, padx=5, pady=5)
        self.__password_input_first.grid(row=4, column=1, columnspan=2, padx=5, pady=5)
        self.__password_input_second.grid(row=5, column=1, columnspan=2, padx=5, pady=5)
        self.__login_button_button.grid(row=6, column=0, padx=10, pady=10)
        self.__checkbox.grid(row=6, column=1, padx=10, pady=10)
        self.__register_button.grid(row=6, column=2, padx=10, pady=10)

    def _login_button_action(self):
        self.app.show_frame("login")

    # if user is not exist, then we proceed the next step.
    # Also we are checking if all input fields are filled,
    # then we check for matching passwords
    def _register_button_action(self):
        if self.__username_input.get() == "" or self.__password_input_first.get() == "" or self.__password_input_second.get() == "":
            self.app.popup(self, "One of the fields is empty.", "red")
        else:
            user_exists = self.app.database_manager.check_if_user_exists(self.__name_var.get())
            # check if user exists
            if user_exists:
                self.app.popup(self, "User already exists.", "red")
            else:
                if self.__password_input_first.get() == self.__password_input_second.get():
                    # do registration here
                    self.app.auth.register(self.__name_var.get(), self.__password_var_first.get())
                    self.app.popup(self, "Successful registration.", "lightgreen")
                    self.app.show_frame("dashboard")

                else:
                    # do popup, that password does not match
                    self.app.popup(self, "Passwords do not match.", "red")

    def _checkbox_changed_action(self):
        if self.__checkbox_var.get():
            self.__password_input_first.config(show="")
            self.__password_input_second.config(show="")
        else:
            self.__password_input_first.config(show="*")
            self.__password_input_second.config(show="*")

    def update_frame(self):
        self.__username_input.delete(0, tk.END)
        self.__password_input_first.delete(0, tk.END)
        self.__password_input_second.delete(0, tk.END)
        self.__checkbox_var.set(False)
        self.__password_input_first.config(show="*")
        self.__password_input_second.config(show="*")