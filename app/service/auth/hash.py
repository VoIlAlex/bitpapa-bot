import bcrypt


def _encode(password: str) -> bytes:
    # bcrypt uses 72 bytes at most. Older versions cut the rest off, 5.0 raises an error instead.
    return password.encode("UTF-8")[:72]


class HashService:
    @staticmethod
    def hash_password(password: str) -> str:
        salt = bcrypt.gensalt()
        hashed = bcrypt.hashpw(_encode(password), salt)
        return hashed.decode("UTF-8")

    @staticmethod
    def check_password(password: str, password_hash: str) -> bool:
        return bcrypt.checkpw(_encode(password), password_hash.encode("UTF-8"))
