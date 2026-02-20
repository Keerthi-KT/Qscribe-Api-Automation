"""Module which handles the Login and Authentication"""
import asyncio
import datetime
from json import JSONDecodeError

import httpx

from api_config import BackendConfig
from api_endpoints import LOGIN_URL, API_REPORT, DEVICE_TYPE
from component_enum import SYSTEM


# GLOBAL_CLIENT

GLOBAL_CLIENT = httpx.AsyncClient(
    # 1. HIGH CONCURRENCY:
    limits=httpx.Limits(max_connections=100, max_keepalive_connections=100),

    # 2. SMART TIMEOUTS:
    timeout=httpx.Timeout(15.0, connect=3.0),

    # 3. ROBUSTNESS:
    # Automatically retry 3 times if there is a network blip (e.g., Wi-Fi drop).
    # transport=httpx.AsyncHTTPTransport(retries=3),

    # 4. PERFORMANCE (HTTP/2):
    # FastAPI/Uvicorn supports HTTP/2. This allows multiple requests
    # to travel over a SINGLE TCP connection, reducing latency significantly.
    http2=True
)


class Login:
    """Class which handles the Login and App Configuration"""
    @classmethod
    async def login_to_app(cls, user_name, password):

        # Check for Simulation Mode
        if BackendConfig.SIMULATION:
            if user_name == 'admin_user' and password == 'admin_pass':
                # 2. Config API Call on Successful Login
                return await cls._fetch_app_config()
            else:
                detail = "Invalid Username or Password"
                report = API_REPORT(feedback=False, response=detail)
                return report

        else:
            try:
                # 1. Login API Call
                # Assuming the login endpoint is /login
                params = {"username": user_name, "password": password}
                response = await asyncio.wait_for(GLOBAL_CLIENT.post(LOGIN_URL, json=params), timeout=2.0)
                if response.status_code == 200:
                    data = response.json()
                    BackendConfig.set_headers(access_token=data.get("access_token", ""))
                    BackendConfig.renew_session(response)
                    # 2. Config API Call on Successful Login
                    return await cls._fetch_app_config()

                else:
                    # Handle non-200 responses safely
                    try:
                        # Try to get error details from JSON
                        detail = response.json().get("detail", f"Error {response.status_code}")
                    except JSONDecodeError:
                        # Fallback if the error response isn't JSON (e.g., 500 Server Error HTML or 404 Not Found)
                        detail = f"Encoder Error {response.status_code}: {response.text[:100]}"  # Show first 100 chars

                    report = API_REPORT(feedback=False, response=detail)
                    return report

            except httpx.RequestError:
                detail = "Connection Error: Failed to reach the server."
                report = API_REPORT(feedback=False, response=detail)
                return report

            except asyncio.TimeoutError:
                detail = "Connection Error: Failed to reach the server."
                report = API_REPORT(feedback=False, response=detail)
                return report

            except Exception as e:
                detail = f"An unexpected error occurred: {str(e)}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    @classmethod
    async def _fetch_app_config(cls):
        """Fetches the machine's primary app configuration after successful login."""
        if BackendConfig.SIMULATION:
            device_type = SYSTEM.JUPITER
            report = API_REPORT(feedback=True, response={'device_type': device_type})
            return report
        else:
            try:
                response = await asyncio.wait_for(GLOBAL_CLIENT.get(DEVICE_TYPE), timeout=2.0)
                if response.status_code == 200:
                    data = response.json()
                    report = API_REPORT(feedback=True, response=data)
                else:
                    report = API_REPORT(feedback=False, response='Failed to fetch the device type')
                return report

            except (asyncio.TimeoutError, Exception):
                detail = "Connection Error: Failed to reach the server."
                report = API_REPORT(feedback=False, response=detail)
                return report
