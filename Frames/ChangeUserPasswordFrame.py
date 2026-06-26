import tkinter as tk
from Encryption import Encryption
from Generator import StrongPasswordGenerator

class ChangeUserPasswordFrame(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)

        self.app = app
        self.__password = None
        # input variables
        self.__name_var = tk.StringVar()
        self.__passw_var = tk.StringVar()
        self.__repeat_passw_var = tk.StringVar()
        self.__checkbox_var = tk.BooleanVar()

        # widgets
        # checkbox
        self.__checkbox = tk.Checkbutton(
            self,
            text="Show password",
            variable=self.__checkbox_var,
            command=self._checkbox_changed_action
        )

        # main widgets
        self.__title_label = tk.Label(self, text="Change user password", font=("Arial", 20))
        self.__old_password_label = tk.Label(self, text="Old password", font=("Arial", 12))
        self.__new_password_label = tk.Label(self, text="New password", font=("Arial", 12))
        self.__new_password_repeat_label = tk.Label(self, text="Password repeat", font=("Arial", 12))

        self.__password_old_input = tk.Entry(self, width=40, textvariable=self.__name_var, font=('calibre', 10, 'normal'))
        self.__password_new_input = tk.Entry(self, width=40, textvariable=self.__passw_var, font=('calibre', 10, 'normal'))
        self.__password_repeat_input = tk.Entry(self, width=40, textvariable=self.__repeat_passw_var,
                                             font=('calibre', 10, 'normal'))


        self.__update_password_button = tk.Button(self, text="Update password",
                                                  command=lambda: self._update_password_action(),
                                                  bg="darkblue", foreground="white", activebackground="lightgreen", activeforeground="black")
        self.__generate_strong_password_button = tk.Button(self, text="Generate strong password",
                                                  command=lambda: self._generate_password_action(),
                                                  bg="Orange", foreground="white", activebackground="lightgreen",
                                                  activeforeground="black")

        self.__go_back_button = tk.Button(self, text="Go to dashboard",
                                          command=lambda: self._go_back_button_action(),
                                          bg="white", activebackground="lightgreen", activeforeground="black", border=1)
        self.place_widgets()

    def place_widgets(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)
        self.grid_columnconfigure(3, weight=1)

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(6, weight=1)

        self.__title_label.grid(row=1, columnspan=4, column=0, sticky="s", padx=5, pady=5)
        self.__old_password_label.grid(row=2, column=0, padx=5, pady=5)
        self.__new_password_label.grid(row=3, column=0, padx=5, pady=5)
        self.__new_password_repeat_label.grid(row=4, column=0, padx=5, pady=5)
        self.__password_old_input.grid(row=2, column=1, columnspan=3, padx=5, pady=5)
        self.__password_new_input.grid(row=3, column=1, columnspan=3, padx=5, pady=5)
        self.__password_repeat_input.grid(row=4, column=1, columnspan=3, padx=5, pady=5)

        self.__go_back_button.grid(row=5, column=0, padx=10, pady=10)
        self.__checkbox.grid(row=5, column=1, padx=10, pady=10)
        self.__generate_strong_password_button.grid(row=5, column=2, padx=10, pady=10)
        self.__update_password_button.grid(row=5, column=3, padx=10, pady=10)

    def _generate_password_action(self):
        self.__password_new_input.delete(0, tk.END)
        self.__password_repeat_input.delete(0, tk.END)
        password = StrongPasswordGenerator.generate_strong_password()
        self.__password_new_input.insert(0, password)
        self.__password_repeat_input.insert(0, password)



    # if there is nothing in fields, then we will alert the user
    # else update password
    def _update_password_action(self):
        result = self.app.auth.check_password(self.__password_old_input.get())
        if self.__password_old_input.get() == "" or self.__password_new_input.get() == "" or self.__password_repeat_input.get() == "":
            self.app.popup(self, "One of the fields is empty.", "red")
        # check if password matches with old password
        elif result == False:
            self.app.popup(self, "Your password is incorrect.", "red")
        # check if new passwords match
        elif self.__password_new_input.get() != self.__password_repeat_input.get():
            self.app.popup(self, "Passwords do not match.", "red")
        # if these two are true, then I need to decrypt everything in the database.
        # save it, then encrypt it with new password
        else:
            # decrypt everything
            user_id = self.app.auth.user_id
            old_key = self.app.auth.key
            passwords = self.app.database_manager.get_all_passwords_of_user(user_id)
            # I need to change only encrypted parts of passwords
            # I need their ids, password name, password itself
            passwords = Encryption.build_password_view_model(old_key, passwords)


            notes = self.app.database_manager.get_all_notes_of_user(user_id)
            # I need to change only encrypted parts of notes
            # I need to change name of the note and note itself, also Id of the note
            notes = Encryption.build_notes_view_model(old_key, notes)

            # change it
            # generate new salt and rewrite it to user (update salt)
            new_password = self.__password_new_input.get()
            new_salt = self.app.auth.generate_salt()

            new_hash = self.app.auth.hash_password(
                new_password,
                new_salt
            )

            new_key = self.app.auth.generate_key(
                new_password,
                new_salt
            )

            # rewrite new hash to the user

            # encrypt decrypted data
            for item in passwords:
                enc_name = Encryption.encrypt(new_key, item["name"])
                enc_password = Encryption.encrypt(new_key, item["password"])

                self.app.database_manager.update_password_encrypted(
                    item["id"],
                    enc_name,
                    enc_password
                )
            for item in notes:
                enc_name = Encryption.encrypt(new_key, item["name"])
                enc_text = Encryption.encrypt(new_key, item["text"])
                enc_date = Encryption.encrypt(new_key, item["date_created"])

                self.app.database_manager.update_note_encrypted(
                    item["id"],
                    enc_name,
                    enc_text,
                    enc_date
                )

            self.app.database_manager.update_user_credentials(
                user_id,
                new_hash,
                new_salt
            )

            # Update auth object
            self.app.auth.key = new_key
            self.app.show_frame('dashboard')



    def _go_back_button_action(self):
        self.app.show_frame('dashboard')

    def _checkbox_changed_action(self):
        if self.__checkbox_var.get():
            self.__password_old_input.config(show="")
            self.__password_new_input.config(show="")
            self.__password_repeat_input.config(show="")
        else:
            self.__password_old_input.config(show="*")
            self.__password_new_input.config(show="*")
            self.__password_repeat_input.config(show="*")


    def update_frame(self):
        # get data from database

        self.__password_old_input.delete(0, tk.END)
        self.__password_new_input.delete(0, tk.END)
        self.__password_repeat_input.delete(0, tk.END)

        # decrypted_password_name = Encryption.decrypt(self.app.auth.key, self.__password[1])
        # decrypted_password = Encryption.decrypt(self.app.auth.key, self.__password[2])
        #
        # self.__password_old_input.insert(0, decrypted_password_name)
        # self.__password_new_input.insert(0, decrypted_password)

        self.__checkbox_var.set(False)
        self.__password_old_input.config(show="*")
        self.__password_new_input.config(show="*")
        self.__password_repeat_input.config(show="*")


