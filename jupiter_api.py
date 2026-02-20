"""Module which handles the Jupiter Manager API"""

# API Imports
import asyncio
import httpx

# SIM Imports
import random

# Other Imports
from api_endpoints import API_REPORT, get_valid_items, JupiterManager, \
    API_HEALTH, BACKEND_SERVICE_VERSION, APP_VERSION
from api_config import BackendConfig
from login_api import Login
from component_enum import Status


# GLOBAL_CLIENT
GLOBAL_CLIENT = httpx.AsyncClient(
    # 1. HIGH CONCURRENCY:
    limits=httpx.Limits(max_connections=100, max_keepalive_connections=100),

    # 2. SMART TIMEOUTS:
    timeout=httpx.Timeout(10.0, connect=3.0),

    # # 3. ROBUSTNESS:
    # # Automatically retry 3 times if there is a network blip (e.g., Wi-Fi drop).
    # transport=httpx.AsyncHTTPTransport(retries=3),

    # 4. PERFORMANCE (HTTP/2):
    # FastAPI/Uvicorn supports HTTP/2. This allows multiple requests
    # to travel over a SINGLE TCP connection, reducing latency significantly.
    http2=True
)


class JupiterApiController:
    """Class which holds the API calls"""

    # ==========================================================
    # API Health
    # ==========================================================

    @classmethod
    async def get_api_health(cls):
        """ Method to get api health status"""
        # Simulation Mode
        if BackendConfig.SIMULATION:
            # await asyncio.sleep(5)
            report = API_REPORT(feedback=True, response=True)
            return report

        else:
            try:

                api_to_call = API_HEALTH
                response = await GLOBAL_CLIENT.get(api_to_call, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    value_retrieved = data.get('api_status', False)
                    status = True if value_retrieved == 'healthy' else False
                    report = API_REPORT(feedback=True, response=status, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Get API Status:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    # ==========================================================
    # Device Information API CALL
    # ==========================================================

    @classmethod
    async def read_manufacturer(cls):
        """ Method to read Manufacturer """
        # Simulation Mode
        if BackendConfig.SIMULATION:
            # await asyncio.sleep(5)
            manufacturer = "ANORA"
            report = API_REPORT(feedback=True, response=manufacturer)
            return report

        # API Mode
        else:
            try:
                api_to_call = JupiterManager.manufacturer
                response = await GLOBAL_CLIENT.get(api_to_call, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    manufacturer = data.get('content', 'N/A')
                    report = API_REPORT(feedback=True, response=manufacturer, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Read Manufacturer:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    @classmethod
    async def read_device_type(cls):
        """ Method to read Device Type """
        # Simulation Mode
        if BackendConfig.SIMULATION:
            device_type = "jupiter"
            report = API_REPORT(feedback=True, response=device_type)
            return report

        # API Mode
        else:
            try:
                # TODO check response
                api_to_call = JupiterManager.device_type
                response = await GLOBAL_CLIENT.get(api_to_call, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    device_type = data["content"]
                    report = API_REPORT(feedback=True, response=device_type, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Read Device Type:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    @classmethod
    async def read_firmware_version(cls):
        """ Method to read Firmware Version """
        # Simulation Mode
        if BackendConfig.SIMULATION:
            version = "0.3.4"
            report = API_REPORT(feedback=True, response=version)
            return report

        # API Mode
        else:
            try:
                api_to_call = JupiterManager.firmware_version
                response = await GLOBAL_CLIENT.get(api_to_call, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    version = data.get('content', 'N/A')
                    report = API_REPORT(feedback=True, response=version, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Read Firmware Version:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    @classmethod
    async def read_backend_service_version(cls):
        """ Method to read Backend Service Version """
        # Simulation Mode
        if BackendConfig.SIMULATION:
            version = "0.5.4"
            report = API_REPORT(feedback=True, response=version)
            return report

        # API Mode
        else:
            try:
                api_to_call = BACKEND_SERVICE_VERSION
                response = await GLOBAL_CLIENT.get(api_to_call)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    version = data.get('content', 'N/A')
                    report = API_REPORT(feedback=True, response=version, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Read Backend Service Version:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    @classmethod
    async def read_frontend_service_version(cls):
        """ Method to read Frontend App Version """
        report = API_REPORT(feedback=True, response=APP_VERSION)
        return report

    @classmethod
    async def read_serial_number(cls):
        """ Method to read Serial Number """
        # Simulation Mode
        if BackendConfig.SIMULATION:
            serial_number = "0"
            report = API_REPORT(feedback=True, response=serial_number)
            return report

        # API Mode
        else:
            try:
                # TODO check response
                api_to_call = JupiterManager.serial_number
                response = await GLOBAL_CLIENT.get(api_to_call, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    serial_number = data["content"]
                    report = API_REPORT(feedback=True, response=serial_number, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Read Serial Number:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    @classmethod
    async def write_serial_number(cls, serial_number):
        """ Method to set Serial Number """

        # Simulation Mode
        if BackendConfig.SIMULATION:
            status = "0"
            report = API_REPORT(feedback=True, response=status)
            return report

        # API Mode
        else:
            try:
                # TODO check response
                api_to_call = JupiterManager.serial_number
                params = {'serial_number': serial_number}
                response = await GLOBAL_CLIENT.post(api_to_call, params=params, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    serial_number = data["content"]
                    report = API_REPORT(feedback=True, response=serial_number, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Set Serial Number:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    # ==========================================================
    # EMO Status API CALL
    # ==========================================================

    @classmethod
    async def read_emo_status(cls):
        """ Method to read EMO Status """
        # Simulation Mode
        if BackendConfig.SIMULATION:
            report = API_REPORT(feedback=True, response=True)
            return report

        else:
            try:

                api_to_call = JupiterManager.emo_status
                response = await GLOBAL_CLIENT.get(api_to_call, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    value_retrieved = data.get('content', [0])
                    status = True if value_retrieved == [0] else False
                    report = API_REPORT(feedback=True, response=status, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Read EMO Status:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    # ==========================================================
    # Dock Status API CALL
    # ==========================================================

    @classmethod
    async def read_dock_status(cls):
        """ Method to read Dock Status """
        # Simulation Mode
        if BackendConfig.SIMULATION:
            status = True
            report = API_REPORT(feedback=True, response=status)
            return report

        else:
            try:

                api_to_call = JupiterManager.dock_status
                response = await GLOBAL_CLIENT.get(api_to_call, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    value_retrieved = data.get('content', [0])
                    status = True if value_retrieved == [1] else False
                    report = API_REPORT(feedback=True, response=status, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Read Dock Status:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    # ==========================================================
    # Temperatures API CALL
    # ==========================================================

    @classmethod
    async def read_temperatures(cls):
        """Method to read Temperature Status"""

        # Simulation Mode
        if BackendConfig.SIMULATION:
            response = {'1': 33, '2': 44, '3': 55, '4': 45, '5': 34, '6': 23, '7': 56, '8': 50}
            # --- Parameters for the change ---
            NUM_CHANGES = 6
            MIN_NEW_VALUE = 10
            MAX_NEW_VALUE = 90
            response_keys = list(response.keys())
            if len(response_keys) >= NUM_CHANGES:
                keys_to_change = random.sample(response_keys, NUM_CHANGES)
                for key in keys_to_change:
                    new_value = random.randint(MIN_NEW_VALUE, MAX_NEW_VALUE)
                    response[key] = new_value

            # Generate Report
            report = API_REPORT(feedback=True, response=response)
            return report

        # API Mode
        else:
            try:

                # Fetch Required Data to call the API
                api_to_call = JupiterManager.temperatures

                # API Call
                response = await GLOBAL_CLIENT.get(api_to_call, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    # Reconstruct the values
                    result = {str(k): v['value'] for k, v in data["content"].items()}
                    # Generate Report
                    report = API_REPORT(feedback=True, response=result, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Read Temperatures:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    @classmethod
    async def write_temperature_threshold(cls, threshold_low=None, threshold_high=None):
        """ Method to Write Temperature Threshold """

        # Simulation Mode
        if BackendConfig.SIMULATION:
            report = API_REPORT(feedback=True, response=True)
            return report

        # API Mode
        else:
            try:

                api_to_call = JupiterManager.temperature_threshold
                params = {'value': threshold_high}
                response = await GLOBAL_CLIENT.post(api_to_call, params=params, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    report = API_REPORT(feedback=True, response=True, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Write Temperature Threshold:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    @classmethod
    async def read_temperature_thresholds(cls):
        """ Method to Temperature Thresholds """
        # Simulation Mode
        if BackendConfig.SIMULATION:
            thresholds = {'low': 0, 'high': 50}
            report = API_REPORT(feedback=True, response=thresholds)
            return report

        # API Mode
        else:
            try:

                api_to_call = JupiterManager.temperature_threshold
                response = await GLOBAL_CLIENT.get(api_to_call, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    # Reconstruct
                    thresholds = {'low': 0, 'high': data.get('content', 0)}
                    report = API_REPORT(feedback=True, response=thresholds, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Read Temperature Threshold:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    # ==========================================================
    # Heat Sink Fans API CALL
    # ==========================================================

    @classmethod
    async def read_fan_speeds(cls):
        """Method to read Heat Sink Fan Speeds"""

        # Simulation Mode
        if BackendConfig.SIMULATION:
            response = {'1': 33, '2': 44, '3': 55, '4': 45}
            # --- Parameters for the change ---
            NUM_CHANGES = 4
            MIN_NEW_VALUE = 10
            MAX_NEW_VALUE = 90
            response_keys = list(response.keys())
            if len(response_keys) >= NUM_CHANGES:
                keys_to_change = random.sample(response_keys, NUM_CHANGES)
                for key in keys_to_change:
                    new_value = random.randint(MIN_NEW_VALUE, MAX_NEW_VALUE)
                    response[key] = new_value

            # Generate Report
            report = API_REPORT(feedback=True, response=response)
            return report

        # API Mode
        else:
            try:

                # Fetch Required Data to call the API
                api_to_call = JupiterManager.heat_sink_fan_speeds
                # TODO
                params = {"sensor_bank": ""}

                # API Call
                response = await GLOBAL_CLIENT.get(api_to_call, params=params, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    # Reconstruct the values
                    result = {str(k): v['value'] for k, v in data["content"].items()}
                    # Generate Report
                    report = API_REPORT(feedback=True, response=result, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Read Fan Speeds:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    # ==========================================================
    # Power Supply API CALL
    # ==========================================================

    @classmethod
    async def write_power_supply_status(cls, status: bool):
        """ Method to Write Power Supply Status"""
        # Simulation Mode
        if BackendConfig.SIMULATION:
            return API_REPORT(feedback=True, response=True)

        # API Mode
        else:
            try:

                status_param = Status.ENABLE.lower() if status else Status.DISABLE.lower()
                params = {'state': status_param}

                api_to_call = JupiterManager.power_supply_write

                response = await GLOBAL_CLIENT.post(api_to_call, params=params, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    report = API_REPORT(feedback=True, response=True, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Write Power Supply Status:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    @classmethod
    async def read_power_supply_status(cls):
        """ Method to read Cell Power Supply Status"""

        # Simulation Mode
        if BackendConfig.SIMULATION:
            status = True
            return API_REPORT(feedback=True, response=status)

        # API Mode
        else:
            try:

                api_to_call = JupiterManager.power_supply_read
                response = await GLOBAL_CLIENT.get(api_to_call, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    status = data.get('content', 'OFF state')
                    status = True if status == 'ON state' else False
                    report = API_REPORT(feedback=True, response=status, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Read Power Supply Status:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    # ==========================================================
    # Contactor API CALL
    # ==========================================================

    @classmethod
    async def write_contactor_status(cls, status: bool):
        """ Method to Write Contactor Status"""
        # Simulation Mode
        if BackendConfig.SIMULATION:
            return API_REPORT(feedback=True, response=True)

        # API Mode
        else:
            try:

                # Construct params
                status_param = Status.CLOSE if status else Status.OPEN
                params = {'contactor_control': status_param}
                api_to_call = JupiterManager.contactor

                response = await GLOBAL_CLIENT.post(api_to_call, params=params, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    report = API_REPORT(feedback=True, response=True, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Write Contactor Status:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    @classmethod
    async def read_contactor_status(cls):
        """ Method to read Contactor Status"""

        # Simulation Mode
        if BackendConfig.SIMULATION:
            status = True
            return API_REPORT(feedback=True, response=status)

        # API Mode
        else:
            try:

                api_to_call = JupiterManager.contactor
                response = await GLOBAL_CLIENT.get(api_to_call, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    status = data.get('content').get('1', False)
                    report = API_REPORT(feedback=True, response=status, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Read Contactor Status:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    # ==========================================================
    # Monitor API CALL
    # ==========================================================

    @classmethod
    async def write_monitor_status(cls, status: bool):
        """ Method to Write Monitor Status"""
        # Simulation Mode
        if BackendConfig.SIMULATION:
            return API_REPORT(feedback=True, response=True)

        # API Mode
        else:
            try:

                status_param = 'true' if status else 'false'
                api_to_call = JupiterManager.monitor_write.replace('%status%', status_param)

                response = await GLOBAL_CLIENT.post(api_to_call, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    report = API_REPORT(feedback=True, response=True, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Write Monitor Status:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    @classmethod
    async def read_monitor_status(cls):
        """ Method to read Monitor Status"""

        # Simulation Mode
        if BackendConfig.SIMULATION:
            status = True
            return API_REPORT(feedback=True, response=status)

        # API Mode
        else:
            try:

                api_to_call = JupiterManager.monitor
                response = await GLOBAL_CLIENT.get(api_to_call, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    status = data.get('content', False)
                    report = API_REPORT(feedback=True, response=status, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Read Monitor Status:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    # ==========================================================
    # Z Piston API CALL
    # ==========================================================

    @classmethod
    async def write_z_piston_status(cls, status: bool):
        """ Method to Write Z Piston Status (Engage/Disengage)"""
        # Simulation Mode
        if BackendConfig.SIMULATION:
            return API_REPORT(feedback=True, response=True)

        # API Mode
        else:
            try:

                api_to_call = JupiterManager.engage if status else JupiterManager.disengage

                response = await GLOBAL_CLIENT.post(api_to_call, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    report = API_REPORT(feedback=True, response=True, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Write Z Piston Status:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    @classmethod
    async def read_z_piston_status(cls):
        """ Method to read Z Piston Status"""

        # Simulation Mode
        if BackendConfig.SIMULATION:
            status = True
            return API_REPORT(feedback=True, response=status)

        # API Mode
        else:
            try:

                api_to_call = JupiterManager.engage
                response = await GLOBAL_CLIENT.get(api_to_call, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    status = data.get('content', 0)
                    status = True if status == 10 else False
                    report = API_REPORT(feedback=True, response=status, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Read Z Piston Status:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    # ==========================================================
    # Tray Lock API CALL
    # ==========================================================

    @classmethod
    async def write_tray_lock_status(cls, status: bool):
        """ Method to Write Tray Lock Status (Lock/Unlock)"""
        # Simulation Mode
        if BackendConfig.SIMULATION:
            return API_REPORT(feedback=True, response=True)

        # API Mode
        else:
            try:

                # Construct params
                status_param = Status.LOCK.upper() if status else Status.UNLOCK.upper()
                params = {'state': status_param}

                api_to_call = JupiterManager.tray_lock

                response = await GLOBAL_CLIENT.post(api_to_call, params=params, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    report = API_REPORT(feedback=True, response=True, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Write Tray Lock Status:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    @classmethod
    async def read_tray_lock_status(cls):
        """ Method to read Tray Lock Status"""

        # Simulation Mode
        if BackendConfig.SIMULATION:
            status = True
            return API_REPORT(feedback=True, response=status)

        # API Mode
        else:
            try:

                api_to_call = JupiterManager.tray_lock
                response = await GLOBAL_CLIENT.get(api_to_call, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    status = data.get('content', [0])
                    status = True if status == [1] else False
                    report = API_REPORT(feedback=True, response=status, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Read Tray Lock Status:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    # ==========================================================
    # Actuation Status API CALL
    # ==========================================================

    @classmethod
    async def read_actuation_sensors_status(cls):
        """ Method to read Actuation Sensors Status """
        # Simulation Mode
        if BackendConfig.SIMULATION:
            status = [True, False]
            i = random.randint(0, 1)
            response = [status[i]]
            report = API_REPORT(feedback=True, response=response)
            return report

        else:
            try:

                api_to_call = JupiterManager.actuation_status
                response = await GLOBAL_CLIENT.get(api_to_call, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    # expecting = [True]
                    value_retrieved = data.get('content')[0]
                    report = API_REPORT(feedback=True, response=value_retrieved, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Read Actuation Sensors Status:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    # ==========================================================
    # Active Cooling API CALL
    # ==========================================================

    @classmethod
    async def write_active_cooling_status(cls, status: bool):
        """ Method to Write Active Cooling Status (On/Off)"""
        # Simulation Mode
        if BackendConfig.SIMULATION:
            return API_REPORT(feedback=True, response=True)

        # API Mode
        else:
            try:

                status_param = Status.ENABLE.lower() if status else Status.DISABLE.lower()
                api_to_call = JupiterManager.active_cooling_write.replace('%status%', status_param)

                response = await GLOBAL_CLIENT.post(api_to_call, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    report = API_REPORT(feedback=True, response=True, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Write Active Cooling Status:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    @classmethod
    async def read_active_cooling_status(cls):
        """ Method to read Active Cooling Status"""

        # Simulation Mode
        if BackendConfig.SIMULATION:
            status = True
            return API_REPORT(feedback=True, response=status)

        # API Mode
        else:
            try:

                api_to_call = JupiterManager.active_cooling_read
                response = await GLOBAL_CLIENT.get(api_to_call, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    status = True if data.get('content') == [1] else False
                    report = API_REPORT(feedback=True, response=status, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Read Active Cooling Status:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    # ==========================================================
    # PSU Voltage / Current / Feedback API CALL
    # ==========================================================

    @classmethod
    async def write_psu_voltage(cls, voltage: float):
        """ Method to Set PSU Voltage """
        # Simulation Mode
        if BackendConfig.SIMULATION:
            return API_REPORT(feedback=True, response=True)

        else:
            try:

                api_to_call = JupiterManager.psu_voltage
                params = {"value": voltage}

                response = await GLOBAL_CLIENT.post(api_to_call, params=params, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    report = API_REPORT(feedback=True, response=True, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Write PSU Voltage:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    @classmethod
    async def read_psu_voltage(cls):
        """ Method to read PSU Voltage """
        # Check for Simulation Mode
        if BackendConfig.SIMULATION:
            voltage = random.randint(0, 60)
            return API_REPORT(feedback=True, response=voltage)

        else:
            try:

                api_to_call = JupiterManager.psu_voltage
                response = await GLOBAL_CLIENT.get(api_to_call, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    value_retrieved = data.get('content', 0)
                    report = API_REPORT(feedback=True, response=value_retrieved, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Read PSU Voltage:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    @classmethod
    async def write_psu_current(cls, current: float):
        """ Method to set PSU Current"""
        # Simulation Mode
        if BackendConfig.SIMULATION:
            report = API_REPORT(feedback=True, response=True)
            return report

        else:
            try:

                api_to_call = JupiterManager.psu_current
                params = {"value": current}

                response = await GLOBAL_CLIENT.post(api_to_call, params=params, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    report = API_REPORT(feedback=True, response=True, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Set PSU Current:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    @classmethod
    async def read_psu_current(cls):
        """ Method to read PSU Current"""
        # Check for Simulation Mode
        if BackendConfig.SIMULATION:
            current = random.randint(0, 12)
            report = API_REPORT(feedback=True, response=current)
            return report

        else:
            try:

                api_to_call = JupiterManager.psu_current
                response = await GLOBAL_CLIENT.get(api_to_call, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    value_retrieved = data.get('content', 0)
                    report = API_REPORT(feedback=True, response=value_retrieved, **api_response_data)
                    return report

                else:
                    detail = data.json().get("message", "Unknown error")
                    error_message = f"Failed to Read PSU Current:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    @classmethod
    async def read_feedback_voltage(cls):
        """ Method to read Feedback Voltage (DUT) """
        # Simulation Mode
        if BackendConfig.SIMULATION:
            voltage = random.randint(20, 50)
            report = API_REPORT(feedback=True, response=voltage)
            return report

        else:
            try:

                # Using the feedback_voltage endpoint, but no cell_id needed now
                api_to_call = JupiterManager.feedback_voltage
                response = await GLOBAL_CLIENT.get(api_to_call, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    feedback_voltage = data['content'].get('value', 0)
                    report = API_REPORT(feedback=True, response=feedback_voltage, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Read Feedback Voltage:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    @classmethod
    async def read_voltage_threshold(cls):
        """ Method to read Voltage Threshold"""
        # Simulation Mode
        if BackendConfig.SIMULATION:
            threshold = {'low': 0, 'high': 50.0}
            report = API_REPORT(feedback=True, response=threshold)
            return report

        else:
            try:

                api_to_call = JupiterManager.voltage_threshold

                response = await GLOBAL_CLIENT.get(api_to_call, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    value_retrieved = data.get('content', 0)
                    threshold = {'low': 0, 'high': value_retrieved}
                    report = API_REPORT(feedback=True, response=threshold, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Read Voltage Threshold:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report

    @classmethod
    async def write_voltage_threshold(cls, threshold_low=None, threshold_high=None):
        """ Method to Write Voltage Threshold"""
        # Check for Simulation Mode
        if BackendConfig.SIMULATION:
            report = API_REPORT(feedback=True, response=True)
            return report
        else:
            try:

                api_to_call = JupiterManager.voltage_threshold
                params = {'threshold': threshold_high}

                response = await GLOBAL_CLIENT.post(api_to_call, params=params, headers=BackendConfig.HEADERS)

                BackendConfig.renew_session(response)
                data = response.json()
                api_response_data = get_valid_items(data)

                if response.status_code == 200:
                    report = API_REPORT(feedback=True, response=True, **api_response_data)
                    return report

                else:
                    detail = data.get("message", "Unknown error")
                    error_message = f"Failed to Write Voltage Threshold:\n{detail}"
                    report = API_REPORT(feedback=False, response=error_message, **api_response_data)
                    return report

            except Exception as e:
                detail = f"An unexpected error occurred:\n{e}"
                report = API_REPORT(feedback=False, response=detail)
                return report


async def main():
    """For Internal Testing"""
    controller = JupiterApiController()
    # Login
    res1 = await Login.login_to_app(user_name='admin_user', password='admin_pass')
    print('login_to_app')
    print(res1, '\n')

    # Login
    res1 = await controller.read_tray_lock_status()
    print('read_tray_lock_status')
    print(res1, '\n')


if __name__ == "__main__":
    asyncio.run(main())
