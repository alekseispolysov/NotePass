import secrets
import string

# The sole purpose of this file is to generate strong password on password creation view
# this class is static
class StrongPasswordGenerator:
    @staticmethod
    def generate_strong_password():
        alphabet = string.ascii_letters + string.digits + string.punctuation
        # choosing random characters to generate password
        password = ''.join(secrets.choice(alphabet) for _ in range(20))
        return password