import sqlite3

# sole purpose of this file is to work with database (sqlite3 database)
# it works with appdata.db file. If it does not find one, it creates it

class DatabaseManager:
    def __init__(self):
        # checks if database exists. If not, then it creates it
        self.__conn = sqlite3.connect('appdata.db')
        self.__cursor = self.__conn.cursor()

        # creating all required tables, if does not exist
        self.__cursor.execute('''CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password_hashed TEXT NOT NULL,
            salt TEXT NOT NULL,
            date_last_looged_in TEXT
        )''')

        self.__cursor.execute('''CREATE TABLE IF NOT EXISTS passwords (
            password_id INTEGER PRIMARY KEY AUTOINCREMENT,
            password_name TEXT NOT NULL,
            password TEXT NOT NULL,
            user_id INTEGER NOT NULL
        )''')

        self.__cursor.execute('''
        CREATE TABLE IF NOT EXISTS notes (
        note_id INTEGER PRIMARY KEY AUTOINCREMENT,
        note_name TEXT NOT NULL,
        text TEXT NOT NULL,
        date_created TEXT NOT NULL,
        user_id INTEGER NOT NULL
        )''')

    def create_password(self, password_name, password, user_id):
        self.__cursor.execute("INSERT INTO passwords (password_name, password, user_id) VALUES (?, ?, ?)", (password_name, password, user_id))
        self.__conn.commit()

    def create_note(self, note_name, text, date_created, user_id):
        self.__cursor.execute("INSERT INTO notes (note_name, text, date_created, user_id) VALUES (?, ?, ?, ?)", (note_name, text, date_created, user_id))
        self.__conn.commit()

    def create_user(self, username, password_hashed, salt, date_now):
        self.__cursor.execute('''INSERT INTO users(username, password_hashed, salt, date_last_looged_in)
        VALUES(?, ?, ?, ?)''', (username, password_hashed, salt, date_now))
        self.__conn.commit()


    def check_if_user_exists(self, username):
        self.__cursor.execute("SELECT user_id FROM users WHERE username = ?", (username,))
        row = self.__cursor.fetchone()

        if row is None:
            return False
        else:
            return True

    def get_user_authentication_hash_by_username(self, username):
        self.__cursor.execute("SELECT password_hashed FROM users WHERE username = ?", (username,))
        result = self.__cursor.fetchone()
        return result[0]

    def get_user_authentication_hash_by_user_id(self, user_id):
        self.__cursor.execute("SELECT password_hashed FROM users WHERE user_id = ?", (user_id,))
        result = self.__cursor.fetchone()
        return result[0]

    def get_user_authentication_salt(self, username):
        self.__cursor.execute("SELECT salt FROM users WHERE username = ?", (username,))
        result = self.__cursor.fetchone()
        return result[0]

    def get_specific_password(self, password_id):
        self.__cursor.execute("SELECT * FROM passwords WHERE password_id = ?", (password_id,))
        result = self.__cursor.fetchone()
        return result

    def get_specific_note(self, note_id):
        self.__cursor.execute("SELECT * FROM notes WHERE note_id = ?", (note_id,))
        result = self.__cursor.fetchone()
        return result

    def update_password(self, new_password_name, new_password, password_id):
        self.__cursor.execute(
            "UPDATE passwords SET password_name = ?, password= ? WHERE password_id = ?",
            (new_password_name, new_password, password_id)
        )

        self.__conn.commit()

    def update_user_credentials(self, user_id, password_hash, salt):
        self.__cursor.execute("""
            UPDATE users
            SET password_hashed = ?, salt = ?
            WHERE user_id = ?
        """, (password_hash, salt, user_id))
        self.__conn.commit()

    def update_password_encrypted(self, password_id, password_name, password):
        self.__cursor.execute("""
            UPDATE passwords
            SET password_name = ?, password = ?
            WHERE password_id = ?
        """, (password_name, password, password_id))
        self.__conn.commit()

    def update_note_encrypted(self, note_id, note_name, text, date_created):
        self.__cursor.execute("""
            UPDATE notes
            SET note_name = ?, text = ?, date_created = ?
            WHERE note_id = ?
        """, (note_name, text, date_created, note_id))
        self.__conn.commit()

    def update_note(self, new_note_name, new_note_text, note_id):
        self.__cursor.execute(
            "UPDATE notes SET note_name = ?, text = ? WHERE note_id = ?",
            (new_note_name, new_note_text, note_id)
        )

        self.__conn.commit()

    def get_all_passwords_of_user(self, user_id):
        self.__cursor.execute("SELECT * FROM passwords WHERE user_id = ?", (user_id,))
        result = self.__cursor.fetchall()
        return result

    def get_all_notes_of_user(self, user_id):
        self.__cursor.execute("SELECT * FROM notes WHERE user_id = ?", (user_id,))
        result = self.__cursor.fetchall()
        return result

    def get_user_id(self, username):
        self.__cursor.execute("SELECT user_id FROM users WHERE username = ?", (username,))
        user_id = self.__cursor.fetchone()
        return user_id

    def delete_user(self, user_id):
        self.delete_all_passwords_of_user(user_id)
        self.delete_all_notes_of_user(user_id)

        self.__cursor.execute("DELETE FROM users WHERE user_id = ?", (user_id,))
        self.__conn.commit()

    def delete_all_passwords_of_user(self, user_id):
        self.__cursor.execute("DELETE FROM passwords WHERE user_id = ?", (user_id,))
        self.__conn.commit()

    def delete_all_notes_of_user(self, user_id):
        self.__cursor.execute("DELETE FROM notes WHERE user_id = ?", (user_id,))
        self.__conn.commit()

    def delete_note(self, note_id):
        self.__cursor.execute("""DELETE FROM notes WHERE note_id = ?""", (note_id,))
        self.__conn.commit()

    def delete_password(self, password_id):
        self.__cursor.execute("""DELETE FROM passwords WHERE password_id = ?""", (password_id,))
        self.__conn.commit()

    def __del__(self):
        self.__conn.close()
