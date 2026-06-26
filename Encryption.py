from cryptography.fernet import Fernet

# purpose of this file/class is to encrypt/decrypt information with a provided key
# symmetric encryption system
# AES-128 (Advanced Encryption Standard with 128-bit key)
# AES-128 in CBC mode, PKCS7 padding (makes data fit AES block size),
# HMAC-SHA256 for authentication (ensures data wasn’t modified - integrity check)

# this class is static
class Encryption:
    @staticmethod
    def encrypt(key, message: str) -> str:
        # function is typed, so it excpets string and return string
        fernet = Fernet(key)

        message_bytes = message.encode("utf-8")

        encrypted_bytes = fernet.encrypt(message_bytes)
        return encrypted_bytes.decode("utf-8")

    @staticmethod
    def decrypt(key, encrypted_message: str) -> str:
        # function is typed, so it excpets string and return string
        fernet = Fernet(key)

        encrypted_bytes = encrypted_message.encode("utf-8")

        decrypted_bytes = fernet.decrypt(encrypted_bytes)

        return decrypted_bytes.decode("utf-8")


    @staticmethod
    def decrypt_value(fernet, value):
        # this function is used with build_password_view_model and build_notes_view_model
        # otherwise decrypt is used
        # it is faster, because decrypt is creating fernet objects all the time.
        # this is accepting fernet from two functions bellow
        return fernet.decrypt(value.encode("utf-8")).decode("utf-8")

    @staticmethod
    def build_password_view_model(key, passwords_from_db):
        # this function is needed to arrange passwords into a dictionary for easier use. Returns [{},{}, ...]
        fernet = Fernet(key)

        decrypted_data = []

        for password_id, password_name, password, user_id in passwords_from_db:
            decrypted_data.append({
                "id": password_id,
                "name": Encryption.decrypt_value(fernet, password_name),
                "password": Encryption.decrypt_value(fernet, password),
                "user_id": user_id
            })

        return decrypted_data

    @staticmethod
    def build_notes_view_model(key, notes_from_db):
        # this function is needed to arrange passwords into a dictionary for easier use. Returns [{},{}, ...]
        fernet = Fernet(key)

        decrypted_data = []

        for note_id, note_name, text, date_created, user_id in notes_from_db:
            decrypted_data.append({
                "id": note_id,
                "name": Encryption.decrypt_value(fernet, note_name),
                "text": Encryption.decrypt_value(fernet, text),
                "date_created": Encryption.decrypt_value(fernet, date_created),
                "user_id": user_id
            })

        return decrypted_data
