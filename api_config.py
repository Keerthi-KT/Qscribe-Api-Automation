"""Method to have the Backend Configurations"""
import yaml
from typing import Optional
import os

# Absolute path to the file on C drive
# ip_file_path = r"C:\ip_address.txt"
#
# try:
#     with open(ip_file_path, "r", encoding="utf-8") as f:
#         ip_address = f.read().strip()
#
#     if not ip_address:
#         raise ValueError("ip_address.txt is empty.")
#
#     # Use ip_address wherever you used config_data previously
#     print(f"Loaded IP: {ip_address}")
#
# except FileNotFoundError:
#     raise FileNotFoundError(f"ip_address.txt not found at: {ip_file_path}")
# except Exception as e:
#     raise RuntimeError(f"Failed to read ip_address.txt: {e}")
#


def is_running_in_docker():
    return os.path.exists('/.dockerenv')


class BackendConfig:
    """Class to hold Backend Configurations and Auth Session Management"""

    SIMULATION = False
    HEADERS = {}
    # Get the APP_URL from the .yaml file. Provides a default if not found.
    if is_running_in_docker():
        APP_URL: str = "ip_address"
    else:
        APP_URL: str = "ip_address"

    @classmethod
    def set_headers(cls, access_token: Optional[str]):
        """Method to set the Authorization header"""
        if access_token:
            cls.HEADERS = {"Authorization": f"Bearer {access_token}"}
        else:
            cls.HEADERS = {}

    @classmethod
    def renew_session(cls, latest_response):
        """Method to renew the session using a new-access-token from headers"""
        try:
            new_token = latest_response.headers.get("new-access-token")
            if new_token:
                cls.set_headers(new_token)  # Reuse set_headers logic
        except Exception:
            pass
