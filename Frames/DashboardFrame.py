import tkinter as tk
import datetime
from Encryption import Encryption

# Dashboard
# this frame connects all frames together
class DashboardFrame(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)

        self.app = app

        # getting data for the scrollbars (update function)
        self.__passwords = None
        self.__notes = None
        self.__checkbox_var = tk.BooleanVar()

        # definition of widgets

        self.__checkbox = tk.Checkbutton(
            self,
            text="Show passwords",
            variable=self.__checkbox_var,
            command=self._checkbox_changed_action
        )

        # labels
        self.__dashboard_label = tk.Label(self, text="Dashboard")
        self.__note_name_label = tk.Label(self, text="Note name")
        self.__note_date_label = tk.Label(self, text="Date created")

        self.__password_name_label = tk.Label(self, text="Password name")
        self.__password_label = tk.Label(self, text="Password")

        # scrollbars
        self.__notes_scrollbar = tk.Scrollbar(self, orient="vertical")
        self.__notes_options_listbox = tk.Listbox(
            self,
            yscrollcommand=self.__notes_scrollbar.set,
            width=30,
            height=10
        )

        self.__notes_scrollbar.config(
            command=self.__notes_options_listbox.yview
        )


        self.__password_scrollbar = tk.Scrollbar(self, orient="vertical")
        self.__password_options_listbox = tk.Listbox(
            self,
            yscrollcommand=self.__password_scrollbar.set,
            width=30,
            height=10

        )

        self.__password_scrollbar.config(
            command=self.__password_options_listbox.yview
        )

        # buttons
        self.__logout_button = tk.Button(self, text="Logout",
                                      command=lambda: self._logout_button_action(),
                                       bg="orange", highlightbackground="white", fg="white",
                                       activebackground="lightgreen", activeforeground="black")

        self.__change_password_button = tk.Button(self, text="Change user password",
                                         command=lambda: self._change_user_password_button_action(),
                                         bg="orange", highlightbackground="white", fg="white",
                                         activebackground="lightgreen", activeforeground="black")

        self.__clear_all_data_button = tk.Button(self, text="Delete user data",
                                       command=lambda: self._clear_all_data_action(),
                                               bg="red", highlightbackground="white", fg="white",
                                               activebackground="lightgreen", activeforeground="black")

        self.__delete_note_button = tk.Button(self, text="Delete Note",
                                               command=lambda: self._delete_note_action(),
                                            bg="red", highlightbackground="white", fg="white",
                                            activebackground="lightgreen", activeforeground="black")

        self.__view_note_button = tk.Button(self, text="View Note",
                                               command=lambda: self._view_note_action(),
                                               bg="darkblue", foreground="white", activebackground="lightgreen", activeforeground="black")

        self.__add_note_button = tk.Button(self, text="Create Note",
                                               command=lambda: self._add_note_action(),
                                               bg="green", fg="white", activebackground="lightgreen", activeforeground="black")

        self.__delete_password_button = tk.Button(self, text="Delete password",
                                               command=lambda: self._delete_password_action(),
                                                bg="red", highlightbackground="white", fg="white",
                                                activebackground="lightgreen", activeforeground="black")

        self.__view_password_button = tk.Button(self, text="View password",
                                               command=lambda: self._view_password_action(),
                                               bg="darkblue", foreground="white", activebackground="lightgreen", activeforeground="black")

        self.__add_password_button = tk.Button(self, text="Add password",
                                               command=lambda: self._add_password_action(),
                                               bg="green", fg="white", activebackground="lightgreen", activeforeground="black")

        self.__password_view_checkbox = tk.Checkbutton(self, text="View password", command=lambda:self._checkbox_changed_action())


        self._place_widgets()


    def _place_widgets(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(9, weight=1)

        # labels
        self.__dashboard_label.grid(row=0, column=2, padx=5, pady=5)
        self.__note_name_label.grid(row=1, column=1, padx=5, pady=5)
        self.__note_date_label.grid(row=1, column=3, padx=5, pady=5)

        self.__password_name_label.grid(row=1, column=5, padx=5, pady=5)
        self.__password_label.grid(row=1, column=7, padx=5, pady=5)

        # scrollbar
        self.__notes_options_listbox.grid(row=2,sticky="nsew", columnspan=3, column=1, padx=(5, 0), pady=5)
        self.__notes_scrollbar.grid(row=2, sticky="nsw", column=4, padx=(0, 5), pady=5)

        self.__password_options_listbox.grid(row=2, sticky="nsew", columnspan=3, column=5, padx=(5, 0), pady=5)
        self.__password_scrollbar.grid(row=2, sticky="nsw", column=8, padx=(0, 5), pady=5)

        # buttons
        self.__logout_button.grid(row=0, column=1, padx=5, pady=5)
        self.__clear_all_data_button.grid(row=0, column=7, padx=5, pady=5)
        self.__delete_note_button.grid(row=3, column=1, padx=5, pady=5)
        self.__view_note_button.grid(row=3, column=2, padx=5, pady=5)
        self.__add_note_button.grid(row=3, column=3, padx=5, pady=5, sticky="w")
        self.__delete_password_button.grid(row=3, column=5, padx=5, pady=5)
        self.__view_password_button.grid(row=3, column=6, padx=5, pady=5)
        self.__change_password_button.grid(row=0, column=6, padx=10, pady=10)
        self.__add_password_button.grid(row=3, column=7, padx=5, pady=5, sticky="w")
        # checkbox
        self.__checkbox.grid(row=0, column=5, padx=10, pady=10)


    def _logout_button_action(self):
        self.app.auth.logout()
        # create popup on login page?
        self.app.show_frame('login')

    # === 1 ===
    # this is an example of how the acknowledge frame works. It receives functions and text
    # one function is switching view, other is passed by the parameter {
    def _clear_all_data_action(self):
        warning_text_upper = "Are you sure that you want to delete all your user data (with your user)?"
        warning_text_lower = "This action is irreversible. Proceed with caution. Backup recommended."
        self.app.show_frame("acknowledge", acknowledge=[warning_text_upper, warning_text_lower, self._delete_all_data, lambda: self.app.show_frame("dashboard")])

    def _delete_all_data(self):
        user_id = self.app.auth.user_id
        self.app.auth.logout()
        self.app.database_manager.delete_user(user_id)
        self.app.show_frame('login')
    # }

    def _add_note_action(self):
        self.app.show_frame('create_note')

    # === 2 ===
    # this is an example of how the data transfer frames work
    # they fetch data from database by getting an id from the frame before
    def _view_note_action(self):
        selection = self.__notes_options_listbox.curselection()

        if not selection:
            return

        index = selection[0]
        selected_note = self.__notes[index]
        note_id = selected_note["id"]

        self.app.show_frame("edit_note", el_id=note_id)

    # === 1 === {
    def _delete_password_action(self):
        # text 1, 2, first function, second function
        selection = self.__password_options_listbox.curselection()

        if not selection:
            return

        index = selection[0]
        selected_password = self.__passwords[index]
        password_name = selected_password["name"]
        warning_text_upper = f"Are you sure that you want to delete password from:'{password_name}'?"
        warning_text_lower = "This action is irreversible. Proceed with caution."
        self.app.show_frame("acknowledge", acknowledge=[warning_text_upper, warning_text_lower, self._delete_password, lambda: self.app.show_frame("dashboard")])

    def _delete_password(self):

        selection = self.__password_options_listbox.curselection()

        if not selection:
            return

        index = selection[0]
        selected_password = self.__passwords[index]
        password_id = selected_password["id"]

        self.app.database_manager.delete_password(password_id)

        self.app.show_frame("dashboard")

    # }

    # === 1 === {
    def _delete_note_action(self):
        selection = self.__notes_options_listbox.curselection()

        if not selection:
            return

        index = selection[0]
        selected_note = self.__notes[index]
        note_name = selected_note["name"]
        warning_text_upper = f"Are you sure that you want to delete password from:'{note_name}'?"
        warning_text_lower = "This action is irreversible. Proceed with caution."
        self.app.show_frame("acknowledge", acknowledge=[warning_text_upper, warning_text_lower, self._delete_note,
                                                        lambda: self.app.show_frame("dashboard")])



    def _delete_note(self):

        selection = self.__notes_options_listbox.curselection()

        if not selection:
            return

        index = selection[0]
        selected_note = self.__notes[index]
        note_id = selected_note["id"]

        self.app.database_manager.delete_note(note_id)

        self.app.show_frame("dashboard")

    # }

    def _add_password_action(self):
        self.app.show_frame('create_password')

    # === 2 ===
    def _view_password_action(self):
        selection = self.__password_options_listbox.curselection()

        if not selection:
            return

        index = selection[0]
        selected_password = self.__passwords[index]
        password_id = selected_password["id"]

        self.app.show_frame("edit_password", el_id=password_id)




    def _checkbox_changed_action(self):
        if self.__checkbox_var.get():
            self.__password_options_listbox.delete(0, "end")
            self._fill_passwords_listbox(True)
        else:
            self.__password_options_listbox.delete(0, "end")
            self._fill_passwords_listbox(False)

    # function that fills checkbox
    def _fill_passwords_listbox(self, show_passwords):
        for item in self.__passwords:
            password = item["password"]
            if not show_passwords:
                password = "*" * len(password)
            display_text = f"{item['name']}      |      {password}"
            self.__password_options_listbox.insert("end", display_text)

    def _change_user_password_button_action(self):
        self.app.show_frame("change_user_password")

    def update_frame(self):
        self.__password_options_listbox.delete(0, "end")
        self.__notes_options_listbox.delete(0, "end")
        self.__checkbox_var.set(False)
        # get all passwords of user
        user_id = self.app.auth.user_id
        passwords = self.app.database_manager.get_all_passwords_of_user(user_id)
        self.__passwords = Encryption.build_password_view_model(self.app.auth.key, passwords)

        # building passwords listbox
        self._fill_passwords_listbox(False)

        notes = self.app.database_manager.get_all_notes_of_user(user_id)
        self.__notes = Encryption.build_notes_view_model(self.app.auth.key, notes)

        # building notes listbox
        for item in self.__notes:
            # I am doing this, because I write date created to database like datetime converted to string the raw way
            # so in order to get it to the day month year format I need to convert string into datetime, then into
            # string again
            dt = datetime.datetime.strptime(item['date_created'], "%Y-%m-%d %H:%M:%S.%f")
            formatted_date = dt.strftime("%d %B %Y")
            display_text = f"{item['name']}      |     {formatted_date}"
            self.__notes_options_listbox.insert("end", display_text)

