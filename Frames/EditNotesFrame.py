import tkinter as tk
import datetime
from Encryption import Encryption

class EditNotesFrame(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)

        self.app = app
        self.__note = None
        # input variables
        self.__name_var = tk.StringVar()
        self.__text_var = tk.StringVar()

        self.__title_label = tk.Label(self, text="Update Note", font=("Arial", 15))
        self.__name_label = tk.Label(self, text="Note name", font=("Arial", 12))
        self.__note_text_label = tk.Label(self, text="Text", font=("Arial", 12))
        self.__note_date_created_label = tk.Label(self, text="Date created: ", font=("Arial", 12))

        self.__note_name_input = tk.Entry(self, width=40, textvariable=self.__name_var, font=('calibre', 10, 'normal'))
        self.__note_text_input = tk.Text(
            self,
            font=('calibre', 10, 'normal'),
            width=40,
            height=10
        )
        self.__update_note_button = tk.Button(self, text="Save note",
                                      command=lambda: self._update_note_action(),
                                      bg="darkblue", foreground="white", activebackground="lightgreen", activeforeground="black")
        self.__delete_note_button = tk.Button(self, text="Delete note",
                                                command=lambda: self._delete_note_action(),
                                                bg="red", highlightbackground="white", fg="white", activebackground="lightgreen", activeforeground="black")
        self.__go_back_button = tk.Button(self, text="Go to dashboard",
                                         command=lambda: self._go_back_button_action(),
                                         bg="white", activebackground="lightgreen", activeforeground="black", border=1)
        self._place_widgets()

    def _place_widgets(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)


        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(6, weight=1)

        self.__title_label.grid(row=1, columnspan=3, column=0, sticky="s", padx=5, pady=5)
        self.__note_date_created_label.grid(row=2, columnspan=3, column=0, padx=5, pady=5)
        self.__name_label.grid(row=3, column=0, padx=5, pady=5)
        self.__note_text_label.grid(row=4, column=0, padx=5, pady=5)
        self.__note_name_input.grid(row=3, column=1, columnspan=2, padx=5, pady=5)
        self.__note_text_input.grid(row=4, column=1, columnspan=2, padx=5, pady=5)
        self.__update_note_button.grid(row=5, column=2, padx=10, pady=10)
        self.__delete_note_button.grid(row=5, column=1, padx=10, pady=10)
        self.__go_back_button.grid(row=5, column=0, padx=10, pady=10)

    # if there is nothing in fields, then we will alert the user
    # else update note
    def _update_note_action(self):
        if self.__note_name_input.get() == "" or self.__note_text_input.get("1.0", tk.END) == "":
            self.app.popup(self, "One of the fields is empty.", "red")
        else:
            encrypted_note_name = Encryption.encrypt(self.app.auth.key, self.__note_name_input.get())

            encrypted_note_text = Encryption.encrypt(self.app.auth.key, self.__note_text_input.get("1.0", tk.END))

            self.app.database_manager.update_note(encrypted_note_name, encrypted_note_text, self.__note[0])
            self.app.show_frame('dashboard')


    def _go_back_button_action(self):
        self.app.show_frame('dashboard')


    def _delete_note_action(self):
        note_name = Encryption.decrypt(self.app.auth.key,self.__note[1])
        warning_text_upper = f"Are you sure that you want to delete password from:'{note_name}'?"
        warning_text_lower = "This action is irreversible. Proceed with caution."
        self.app.show_frame("acknowledge",
                            acknowledge=[warning_text_upper, warning_text_lower, self._delete_note, lambda: self.app.show_frame("edit_note", el_id=self.__note[0])])


    def _delete_note(self):
        self.app.database_manager.delete_note(self.__note[0])
        self.app.show_frame('dashboard')

    def update_frame(self, el_id):

        self.__note = self.app.database_manager.get_specific_note(el_id)

        self.__note_name_input.delete(0, tk.END)
        self.__note_date_created_label.config(text="Date created: ", font=("Arial", 12))
        self.__note_text_input.delete("1.0", tk.END)

        decrypted_note_name = Encryption.decrypt(self.app.auth.key, self.__note[1])
        decrypted_note_text = Encryption.decrypt(self.app.auth.key, self.__note[2])
        decrypted_note_date_created = Encryption.decrypt(self.app.auth.key, self.__note[3])

        # converting datime (see end of the DashboardFrame.py)
        trd = datetime.datetime.strptime(decrypted_note_date_created, "%Y-%m-%d %H:%M:%S.%f")
        formatted_date = trd.strftime("%d %B %Y")

        self.__note_name_input.insert(0, decrypted_note_name)
        self.__note_text_input.insert("1.0", decrypted_note_text)
        self.__note_date_created_label.config(text=f"Date created: {formatted_date}.", font=("Arial", 12))


