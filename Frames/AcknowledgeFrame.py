import tkinter as tk

# this frame is used to answer yes or no questions
# for example: do you want to delete your password? Yes -> deletes it, No -> go back to do something else
class AcknowledgeFrame(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent)

        self.app = app

        # variables
        self._yes_action = None
        self._no_action = None
        self.__up_label_text = ""
        self.__lower_label_text = ""

        # widgets
        self.__upper_label = tk.Label(self, text="Place holder", font=("Arial", 12))
        self.__lower_label = tk.Label(self, text="Place holder", font=("Arial", 12))

        self.__yes_action_button = tk.Button(self, text="Yes",
                                            command=lambda: self._yes_action(),
                                            bg="red", highlightbackground="white", fg="white",
                                            activebackground="lightgreen", activeforeground="black")
        self.__no_action_button = tk.Button(self, text="No",
                                        command=lambda: self._no_action(),
                                        bg="white", activebackground="lightgreen", activeforeground="black", border=1)

        self._place_widgets()

    def _place_widgets(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(4, weight=1)

        self.__upper_label.grid(row=1, column=0, columnspan=3)
        self.__lower_label.grid(row=2, column=0, columnspan=3)

        self.__no_action_button.grid(row=3, column=0, padx=5, pady=5, sticky="e")
        self.__yes_action_button.grid(row=3, column=2, padx=5, pady=5, sticky="w")

    # every time, when this frame is switched to it autopopulates information from show_case function
    def update_frame(self, acknowledge):
        self.__upper_label.config(text=acknowledge[0])
        self.__lower_label.config(text=acknowledge[1])
        self._yes_action = acknowledge[2]
        self._no_action = acknowledge[3]


