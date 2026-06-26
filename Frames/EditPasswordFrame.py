import tkinter as tk
from Encryption import Encryption

class EditPasswordFrame(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)

        self.app = app
        self.__password = None
        # input variables
        self.__name_var = tk.StringVar()
        self.__passw_var = tk.StringVar()

        # widgets
        self.__title_label = tk.Label(self, text="Update password", font=("Arial", 20))
        self.__name_label = tk.Label(self, text="Password name", font=("Arial", 12))
        self.__password_label = tk.Label(self, text="Password", font=("Arial", 12))

        self.__password_name_input = tk.Entry(self, width=40, textvariable=self.__name_var, font=('calibre', 10, 'normal'))
        self.__password_input = tk.Entry(self, width=40, textvariable=self.__passw_var, font=('calibre', 10, 'normal'))
        self.__update_password_button = tk.Button(self, text="Save password",
                                                  command=lambda: self._update_password_action(),
                                                  bg="darkblue", foreground="white", activebackground="lightgreen", activeforeground="black")
        self.__delete_password_button = tk.Button(self, text="Delete password",
                                                  command=lambda: self._delete_password_action(),
                                                  bg="red", highlightbackground="white", fg="white", activebackground="lightgreen", activeforeground="black")
        self.__go_back_button = tk.Button(self, text="Go to dashboard",
                                          command=lambda: self._go_back_button_action(),
                                          bg="white", activebackground="lightgreen", activeforeground="black", border=1)
        self.place_widgets()

    def place_widgets(self):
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
        self.__update_password_button.grid(row=4, column=2, padx=10, pady=10)
        self.__delete_password_button.grid(row=4, column=1, padx=10, pady=10)
        self.__go_back_button.grid(row=4, column=0, padx=10, pady=10)

    # if there is nothing in fields, then we will alert the user
    # else update password
    def _update_password_action(self):
        if self.__password_name_input.get() == "" or self.__password_input.get() == "":
            self.app.popup(self, "One of the fields is empty", "red")
        else:
            encrypted_password_name = Encryption.encrypt(self.app.auth.key, self.__password_name_input.get())
            encrypted_password = Encryption.encrypt(self.app.auth.key, self.__password_input.get())
            self.app.database_manager.update_password(encrypted_password_name, encrypted_password, self.__password[0])
            self.app.show_frame('dashboard')

    def _go_back_button_action(self):
        self.app.show_frame('dashboard')

    def _delete_password_action(self):
        password_name = Encryption.decrypt(self.app.auth.key, self.__password[1])
        warning_text_upper = f"Are you sure that you want to delete password from:'{password_name}'?"
        warning_text_lower = "This action is irreversible. Proceed with caution."
        self.app.show_frame("acknowledge",
                            acknowledge=[warning_text_upper, warning_text_lower, self._delete_password, lambda: self.app.show_frame("edit_password", el_id=self.__password[0])])


    def _delete_password(self):
        self.app.database_manager.delete_password(self.__password[0])
        self.app.show_frame('dashboard')

    def update_frame(self, el_id):
        # get data from database
        self.__password = self.app.database_manager.get_specific_password(el_id)

        self.__password_name_input.delete(0, tk.END)
        self.__password_input.delete(0, tk.END)

        decrypted_password_name = Encryption.decrypt(self.app.auth.key, self.__password[1])
        decrypted_password = Encryption.decrypt(self.app.auth.key, self.__password[2])

        self.__password_name_input.insert(0, decrypted_password_name)
        self.__password_input.insert(0, decrypted_password)



