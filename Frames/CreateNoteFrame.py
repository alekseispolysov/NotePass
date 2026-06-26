import tkinter as tk
import datetime
from Encryption import Encryption

# this frame is responsible for creating new notes
class CreateNoteFrame(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)

        self.app = app
        # input variables
        self.__name_var = tk.StringVar()
        self.__note_text = tk.StringVar()

        # widgets
        self.__title_label = tk.Label(self, text="Create Note", font=("Arial", 15))
        self.__name_label = tk.Label(self, text="Note name", font=("Arial", 12))
        self.__note_text_label = tk.Label(self, text="Text", font=("Arial", 12))
        self.__note_date_created_label = tk.Label(self, text="Date created: ", font=("Arial", 12))

        self.__name_note_input = tk.Entry(self, width=40, textvariable=self.__name_var, font=('calibre', 10, 'normal'))
        self.__note_text_input = tk.Text(
            self,
            font=('calibre', 10, 'normal'),
            width=40,
            height=10
        )
        self.__create_note_button = tk.Button(self, text="Create note",
                                            command=lambda: self._create_note_action(),
                                            bg="green", foreground="white", activebackground="lightgreen",
                                            activeforeground="black")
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
        self.__note_text_label.grid(row=3, column=0, padx=5, pady=5)
        self.__name_note_input.grid(row=2, column=1, columnspan=2, padx=5, pady=5)
        self.__note_text_input.grid(row=3, column=1, columnspan=2, padx=5, pady=5)
        self.__create_note_button.grid(row=4, column=2, padx=10, pady=10)
        self.__go_back_button.grid(row=4, column=0, padx=10, pady=10)

    # if fields are not empty, then we create note. Else we tell user the problem
    # we immediately take note and encrypt it. Then we sent it to database
    def _create_note_action(self):
        if self.__name_note_input.get() == "" or self.__note_text_input.get("1.0", tk.END) == "":
            self.app.popup(self, "One of the fields is empty.", "red")
        else:
            encrypted_note_name = Encryption.encrypt(self.app.auth.key, self.__name_note_input.get())
            encrypted_note_text = Encryption.encrypt(self.app.auth.key, self.__note_text_input.get("1.0", tk.END))
            date_create = str(datetime.datetime.now())
            encrypted_date_created = Encryption.encrypt(self.app.auth.key, date_create)
            user_id = self.app.auth.user_id
            self.app.database_manager.create_note(encrypted_note_name, encrypted_note_text, encrypted_date_created, user_id)
            self.app.show_frame('dashboard')

    def _go_back_button_action(self):
        self.app.show_frame('dashboard')

    def update_frame(self):
        self.__name_note_input.delete(0, tk.END)
        self.__note_text_input.delete("1.0", tk.END)