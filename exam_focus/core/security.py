import keyring
import logging
from typing import Optional

SERVICE_NAME = "ExamFocusApp"
USERNAME = "master_password"

class SecurityManager:
    def __init__(self):
        pass

    def is_password_set(self) -> bool:
        """Check if a master password has been set."""
        return self.get_password() is not None

    def set_password(self, password: str) -> bool:
        """Set or update the master password."""
        try:
            keyring.set_password(SERVICE_NAME, USERNAME, password)
            return True
        except Exception as e:
            logging.error(f"Failed to set password: {e}")
            return False

    def verify_password(self, input_password: str) -> bool:
        """Verify the input password against the stored master password."""
        stored = self.get_password()
        if stored is None:
            return True # No password set, allow access? Or require setup?
            # Design decision: If no password set, verification passes (or fail if we strictly require setup)
        return input_password == stored

    def get_password(self) -> Optional[str]:
        """Retrieve the password from keyring."""
        try:
            return keyring.get_password(SERVICE_NAME, USERNAME)
        except Exception as e:
            logging.error(f"Failed to retrieve password: {e}")
            return None

    def clear_password(self):
        try:
            keyring.delete_password(SERVICE_NAME, USERNAME)
        except Exception:
            pass
