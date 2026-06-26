import os
import base64
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
# argon2 is a little twitchy, so install argon2-cffi
# import is in the same way
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
import datetime

class Authentication:
    def __init__(self, database_manager):
        self.__key = None
        self.__user_id = None
        self.__database_manager = database_manager
    # function authenticates user, if he is in database and the password hash, matches
    # hashed password in database
    def authenticate(self, username, password):
        user_exists = self.__database_manager.check_if_user_exists(username)
        if not user_exists:
            return False

        ph = PasswordHasher()

        # get password from database function
        hash_from_db = self.__database_manager.get_user_authentication_hash_by_username(username)

        try:
            ph.verify(hash_from_db, password)
            self.derive_key(username, password)
            self.__user_id = self.__database_manager.get_user_id(username)[0]
            return True
        except VerifyMismatchError:
            # I need to VerifyMismatch, cuz it ph.verify throws an error if passwords are not the same
            return False

    def check_password(self, password):
        ph = PasswordHasher()
        hash_from_db = self.__database_manager.get_user_authentication_hash_by_user_id(self.__user_id)

        try:
            ph.verify(hash_from_db, password)
            return True
        except VerifyMismatchError:
            # I need to VerifyMismatch, cuz it ph.verify throws an error if passwords are not the same
            return False



    @property
    def user_id(self):
        return self.__user_id

    @property
    def key(self):
        return self.__key

    @key.setter
    def key(self, value):
        self.__key = value

    @staticmethod
    def generate_salt():
        return os.urandom(16)

    # this function generates key from username provided
    def derive_key(self, username, password):
        # get salt from database
        # salt is just a way to differentiate between same password for multiple users
        # they won't have same key
        salt = self.__database_manager.get_user_authentication_salt(username)

        # key derivation function
        kdf = Scrypt(
            salt=salt, # user salt
            length=32, # key is 32 bytes long
            n=2 ** 14, # CPU/memory cost (slows brute-force attacks)
            r=8, # memory block size factor
            p=1 # parallelism factor
        )

        # gets key from password, that user has entered
        self.__key = base64.urlsafe_b64encode(kdf.derive(password.encode()))

    def register(self, username, password):
        # check if user already exists in database, if not, then add him
        user_exists = self.__database_manager.check_if_user_exists(username)

        if user_exists:
            return False
        else:
            ph = PasswordHasher()
            password_hash = ph.hash(password)

            salt = self.generate_salt()
            date_now = str(datetime.datetime.now())

            self.__database_manager.create_user(username, password_hash, salt, date_now)
            self.derive_key(username, password)
            self.__user_id = self.__database_manager.get_user_id(username)[0]
            return True

    def logout(self):
        self.__key = None
        self.__user_id = None

    def __del__(self):
        self.__key = None
        self.__user_id = None

    @staticmethod
    def generate_key(password, salt):
        kdf = Scrypt(
            salt=salt,
            length=32,
            n=2 ** 14,
            r=8,
            p=1
        )

        return base64.urlsafe_b64encode(
            kdf.derive(password.encode())
        )

    @staticmethod
    def hash_password(password, salt=None):
        # salt parameter is ignored because Argon2 generates its own salt.
        ph = PasswordHasher()
        return ph.hash(password)
