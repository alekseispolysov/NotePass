import tkinter as tk


class LoginFrame(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)

        self.app = app
        # input variables
        self.__name_var = tk.StringVar()
        self.__passw_var = tk.StringVar()
        self.__checkbox_var = tk.BooleanVar()

        # widgets
        self.__checkbox = tk.Checkbutton(
            self,
            text="Show password",
            variable=self.__checkbox_var,
            command=self._checkbox_changed_action
        )


        # main widgets
        self.__title_label = tk.Label(self, text="Welcome to NotePass!", font=("Arial", 20))
        self.__login_label = tk.Label(self, text="Login", font=("Arial", 15))
        self.__name_label = tk.Label(self, text="Username", font=("Arial", 12))
        self.__password_label = tk.Label(self, text="Password", font=("Arial", 12))

        self.__username_input = tk.Entry(self, width=40, textvariable=self.__name_var, font=('calibre', 10, 'normal'))
        self.__password_input = tk.Entry(self, width=40, textvariable=self.__passw_var, show="*", font=('calibre', 10, 'normal'))
        self.__login_button_button = tk.Button(self, text="Login",
                                               command=lambda: self._login_button_action(),
                                               bg="darkblue", foreground="white", activebackground="lightgreen",
                                               activeforeground="black")

        self.__register_button = tk.Button(self, text="Register",
                                           command=lambda: self._register_button_action(),
                                           bg="orange", fg="white", activebackground="lightgreen", activeforeground="black", border=1)

        self._place_widgets()

    def _place_widgets(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(6, weight=1)

        self.__title_label.grid(row=1, columnspan=3, column=0, padx=10, pady=10)
        self.__login_label.grid(row=2, columnspan=3, column=0, sticky="s", padx=5, pady=5)
        self.__name_label.grid(row=3, column=0, padx=5, pady=5)
        self.__password_label.grid(row=4, column=0, padx=5, pady=5)
        self.__username_input.grid(row=3, column=1, columnspan=2, padx=5, pady=5)
        self.__password_input.grid(row=4, column=1, columnspan=2, padx=5, pady=5)
        self.__login_button_button.grid(row=5, column=2, padx=10, pady=10)
        self.__checkbox.grid(row=5, column=1, padx=10, pady=10)
        self.__register_button.grid(row=5, column=0, padx=10, pady=10)

    def _login_button_action(self):
        # If authentication is successful then we switch to dashboard
        authentication_result = self.app.auth.authenticate(self.__name_var.get(), self.__passw_var.get())
        if authentication_result:
            # get into dashboard
            self.app.show_frame("dashboard")
        else:
            self.app.popup(self, "Incorrect username or password.", "red")

    def _checkbox_changed_action(self):
        if self.__checkbox_var.get():
            self.__password_input.config(show="")
        else:
            self.__password_input.config(show="*")

    def _register_button_action(self):
        self.app.show_frame("register")

    def update_frame(self):
        self.__username_input.delete(0, tk.END)
        self.__password_input.delete(0, tk.END)
        self.__checkbox_var.set(False)
        self.__password_input.config(show="*")
