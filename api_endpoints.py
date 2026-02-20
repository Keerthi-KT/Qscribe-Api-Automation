"""Module which contains the Neptune End points"""
from dataclasses import dataclass, field
from typing import Any, Optional
from datetime import datetime
import functools
import asyncio

from api_config import BackendConfig


# ------------------------------------------------------------------------------
@dataclass
class API_REPORT:
    """Class which holds the Api Report content"""

    # Internal Tracking
    feedback: bool
    response: Any

    # API Responses
    # 2. OPTIONAL FIELDS (From API Response)
    # If keys are missing in **data, these default to None
    system_status: Optional[str] = 'OK'
    status: Optional[str] = None
    message: Optional[str] = None
    content: Optional[Any] = None
    error_details: Optional[Any] = None
    # Defaults handled via factories or values
    timestamp: datetime = field(default_factory=datetime.utcnow)
    reports: Optional[Any] = None


# --- DECORATOR DEFINITION ---
def api_timeout(seconds: float = 2):
    def decorator(func):
        @functools.wraps(func)
        async def wrapper(*args, **kwargs):
            try:
                return await asyncio.wait_for(func(*args, **kwargs), timeout=seconds)

            except asyncio.TimeoutError:
                return API_REPORT(
                    feedback=False,
                    response='No response, please check the connection!'
                )
        return wrapper
    return decorator


def get_valid_items(given_json_data):
    # Optional: Filter data to ensure only valid keys are passed
    valid_keys = API_REPORT.__annotations__.keys()
    filtered_data = {k: v for k, v in given_json_data.items() if k in valid_keys}
    return filtered_data
# ------------------------------------------------------------------------------


# URLs
API_HEALTH = f'{BackendConfig.APP_URL}/ping'
LOGIN_URL = f'{BackendConfig.APP_URL}/login'
DEVICE_TYPE = f'{BackendConfig.APP_URL}/fetch_device_type'
NEPTUNE_URL = f"{BackendConfig.APP_URL}/neptune"
ASTRA_URL = f"{BackendConfig.APP_URL}/astra"
JUPITER_URL = f"{BackendConfig.APP_URL}/jupiter"
BACKEND_SERVICE_VERSION = f"{BackendConfig.APP_URL}/api_version"
CELL = "cell"
CELL_ = 'CELL_'

# ------------------------------------------------------------------------------


class NeptuneManager:
    """Class which holds the Neptune Manager Endpoints"""

    # ------------------------------------------------------------------------------
    # Device Info Neptune
    # ------------------------------------------------------------------------------

    # R : Manufacturer
    manufacturer = f'{NEPTUNE_URL}/manufacturer'
    # R : Device Type
    device_type = f'{NEPTUNE_URL}/device_type'
    # R : Firmware Version
    firmware_version = f'{NEPTUNE_URL}/firmware_version'
    # RW : Serial Number
    serial_number = f'{NEPTUNE_URL}/serial_number'

    emo_status = f'{NEPTUNE_URL}/emo'

    # ------------------------------------------------------------------------------
    # Rack
    # ------------------------------------------------------------------------------

    # R : Rack Temperature
    rack_temperature = f'{NEPTUNE_URL}/temperature/fixture/read'
    # RW: Rack Threshold Temperature
    rack_temperature_threshold = f'{NEPTUNE_URL}/temperature/fixture/threshold'

    # ------------------------------------------------------------------------------
    # Manifold
    # ------------------------------------------------------------------------------

    # R : Manifold Pressure
    manifold_supply_pressures = f'{NEPTUNE_URL}/pressure/read/supply'
    manifold_return_pressures = f'{NEPTUNE_URL}/pressure/read/return'
    # RW: Manifold Pressure Alert Threshold
    manifold_pressure_alert_thresholds = f'{NEPTUNE_URL}/pressure/threshold'
    # RW: Manifold Pressure Differential Alert Threshold
    manifold_pressure_differential_alert_thresholds = f'{NEPTUNE_URL}/pressure/differential_threshold'

    # R : Manifold Temperature
    manifold_coolant_temperatures = f'{NEPTUNE_URL}/temperature/water/read'
    # RW: Manifold Threshold Temperature
    manifold_supply_temperature_thresholds = f'{NEPTUNE_URL}/temperature/water/threshold/supply'
    manifold_return_temperature_thresholds = f'{NEPTUNE_URL}/temperature/water/threshold/return'

    # ------------------------------------------------------------------------------
    # Cell
    # ------------------------------------------------------------------------------

    # ---------------------------------------------------------
    # Cell Controls
    # ---------------------------------------------------------

    # R : Power Status for entire Channel (Group of cells)
    cell_power_cell_status = f'{NEPTUNE_URL}/power_cell/status'

    # R: Contactor Control for all Channels
    # W: Add /{channel_id} as a Path Parameter
    cell_contactor_status_channel = f'{NEPTUNE_URL}/power'

    # R Cell Monitor
    cell_monitor_read = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/monitor'
    # W Cell Monitor
    cell_monitor_write = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/monitor/%status%'

    # R: Shutoff Control for all Channels
    # W: Add /{channel_id} as a Path Parameter
    cell_shutoff_status_channel = f'{NEPTUNE_URL}/flow/shutoff'

    # R: Bypass Control for Specific Cell
    cell_bypass_status_read = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/flow/bypass'
    # W: Bypass Control for Specific Cell
    cell_bypass_status_write = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/flow/bypass/%bypass_status%'

    # --------------------------------------------------
    # Cell Piston Actions (Tray & Z-Axis)
    # --------------------------------------------------

    # RW: Tray Eject Action
    cell_tray_piston_eject = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/eject'
    # RW: Tray Load Action
    cell_tray_piston_load = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/load'

    # RW: Trigger Z-Axis Engage
    cell_z_piston_engage = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/engage'
    # RW: Trigger Z-Axis Disengage
    cell_z_piston_disengage = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/disengage'

    # W Cell Load and Engage
    cell_load_and_engage = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/load_and_engage'

    # W Cell Disengage and Eject
    cell_disengage_and_eject = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/disengage_and_eject'

    # ---------------------------------------------------------
    # Cell Sensors & Safety
    # ---------------------------------------------------------

    # R : Door Sensor (Open/Closed)
    cell_door_status = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/door_sensor'
    # R : Dock Sensor (Docked/Undocked)
    cell_dock_status = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/dock_sensor'
    # R : Leak Detection Sensor
    cell_leak_status = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/leak_sensor'

    # R : Cell Temperature Sensors
    cell_temperature_status = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/temperature/fixture/read'
    # RW: Cell Fixture Temperature Threshold
    cell_temperature_threshold = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/temperature/fixture/threshold'

    # ---------------------------------------------------------
    # Cell Current & Voltage
    # ---------------------------------------------------------

    # RW: Set Current
    cell_current = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/current/control'

    # RW: Set Voltage
    cell_voltage = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/voltage/control'

    # RW: Voltage Threshold
    cell_voltage_threshold = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/voltage/threshold'

    # R : Read Actual Voltage Feedback
    cell_feedback_voltage = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/voltage/read'

    # ---------------------------------------------------------
    # Cell Manifold Coolant Status
    # ---------------------------------------------------------

    # --- Cell Manifold Coolant Flow ---

    # R: Supply Flow Rate
    cell_manifold_coolant_supply_flow = f'{NEPTUNE_URL}/flow/read/supply'
    # R: Return Flow Rate
    cell_manifold_coolant_return_flow = f'{NEPTUNE_URL}/flow/read/return'

    # RW: Flow Rate Threshold
    cell_manifold_coolant_flow_thresholds = f'{NEPTUNE_URL}/flow/threshold'

    # --- Cell Manifold Coolant Temperature ---

    # R: Supply Temperature
    cell_manifold_coolant_supply_temperature = f'{NEPTUNE_URL}/temperature/manifold/read/supply'
    # R: Return Temperature
    cell_manifold_coolant_return_temperature = f'{NEPTUNE_URL}/temperature/manifold/read/return'

    # RW: Supply Temperature Thresholds
    cell_manifold_coolant_supply_temperature_thresholds = f'{NEPTUNE_URL}/temperature/water/threshold/channel/supply'
    # RW: Return Temperature Thresholds
    cell_manifold_coolant_return_temperature_thresholds = f'{NEPTUNE_URL}/temperature/water/threshold/channel/return'

    # --- Cell SMPS Status ---

    # R: SMPS
    cell_smps_status_read = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/smps_status'
    # W: SMPS
    cell_smps_status_write = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/smps_control'

    # ---------------------------------------------------------
    # Cell Site Status
    # ---------------------------------------------------------
    # R: Site 0 and Site 1 Coolant Flow
    cell_site_flow_status = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/flow/site/read'
    # RW: Site Flow Threshold
    cell_site_flow_threshold = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/flow/site/threshold'
    # R: Site 0 and Site 1 Coolant Temperature
    cell_site_temperature = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/temperature/water/site/read'
    # RW: Site Temperature Threshold
    cell_site_temperature_threshold = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/temperature/water/site/read/threshold'

    # ---------------------------------------------------------
    # Cell Lock Latch Status
    # ---------------------------------------------------------
    # RW: Lock Latch
    cell_lock_latch = f'{NEPTUNE_URL}/{CELL}/{CELL_}%cell_id%/lock_latch'


class JupiterManager:
    """Class which holds the Jupiter Endpoints"""

    # ------------------------------------------------------------------------------
    # Device Info Jupiter
    # ------------------------------------------------------------------------------

    # R : Manufacturer
    manufacturer = f'{JUPITER_URL}/manufacturer'
    # R : Device Type
    device_type = f'{JUPITER_URL}/device_type'
    # R : Firmware Version
    firmware_version = f'{JUPITER_URL}/firmware_version'
    # RW : Serial Number
    serial_number = f'{JUPITER_URL}/serial_number'

    # R: EMO Status
    emo_status = f'{JUPITER_URL}/emo'
    dock_status = f'{JUPITER_URL}/dock_sensor'
    actuation_status = f'{JUPITER_URL}/actuation_sensors'

    # R: Temperature
    temperatures = f'{JUPITER_URL}/temperature/fixture/read'
    # RW: Threshold Temperature
    temperature_threshold = f'{JUPITER_URL}/temperature/fixture/threshold'

    # R: Heat Sink Fan
    heat_sink_fan_speeds = ''                                      # Not in Excel

    # R: Power
    power_supply_read = f'{JUPITER_URL}/smps_status'
    power_supply_write = f'{JUPITER_URL}/smps_control'

    # RW: Contactor
    contactor = f'{JUPITER_URL}/power'

    # W: Monitor
    monitor = f'{JUPITER_URL}/monitor'
    monitor_write = f'{JUPITER_URL}/monitor/%status%'
    # RW: Engage
    engage = f'{JUPITER_URL}/engage'
    # RW: Disengage
    disengage = f'{JUPITER_URL}/disengage'

    # RW: Tray Lock
    tray_lock = f'{JUPITER_URL}/tray_lock'

    # RW: Cooling
    active_cooling_read = f'{JUPITER_URL}/fans'
    active_cooling_write = f'{JUPITER_URL}/fans/%status%'

    # RW: PSU Voltage
    psu_voltage = f'{JUPITER_URL}/voltage/control'
    # RW: PSU Current
    psu_current = f'{JUPITER_URL}/current/control'
    # R: Feedback Voltage
    feedback_voltage = f'{JUPITER_URL}/voltage/read'
    # RW: Voltage Threshold
    voltage_threshold = f'{JUPITER_URL}/voltage/threshold'

    # RW: Tower Lamp
    tower_lamp = f'{JUPITER_URL}/tower_lamp/mode'
    # RW: Tower Lamp Manual control
    tower_lamp_manual_control = f'{JUPITER_URL}/tower_lamp/control'


class AstraManager:
    """Class which holds the Astra Endpoints"""

    # ------------------------------------------------------------------------------
    # Device Info Astra
    # ------------------------------------------------------------------------------

    # R : Manufacturer
    manufacturer = f'{ASTRA_URL}/manufacturer'
    # R : Device Type
    device_type = f'{ASTRA_URL}/device_type'
    # R : Firmware Version
    firmware_version = f'{ASTRA_URL}/firmware_version'
    # RW : Serial Number
    serial_number = f'{ASTRA_URL}/serial_number'

    # R: System Status
    system_status = ''

    # R: EMO Status
    emo_status = f'{ASTRA_URL}/emo'

    # R: Power
    power_supply_read = f'{ASTRA_URL}/smps_status'
    power_supply_write = f'{ASTRA_URL}/smps_control'

    # R: Dock Status
    dock_status = f'{ASTRA_URL}/dock_sensor'

    # R: Actuation Sensor
    actuation_status = f'{ASTRA_URL}/actuation_sensors'

    # RW: Contactor
    contactor = f'{ASTRA_URL}/power'

    # R: Monitor
    monitor_read = f'{ASTRA_URL}/monitor'
    # W: Monitor
    monitor_write = f'{ASTRA_URL}/monitor/%status%'

    # RW: Tray Lock
    tray_lock = f'{ASTRA_URL}/tray_lock'

    # RW: Upstairs Status
    upstairs_z = f'{ASTRA_URL}/upstairs_ctrl'
    # RW: Downstairs Status
    downstairs_z = f'{ASTRA_URL}/downstairs_ctrl'
    # W: Engage Both End Upstairs & Downstairs
    engage_up_and_down = f'{ASTRA_URL}/engage'
    # W: Disengage Both End Upstairs & Downstairs
    disengage_up_and_down = f'{ASTRA_URL}/disengage'

    # RW: Tower Lamp
    tower_lamp = f'{ASTRA_URL}/tower_lamp/mode'
    # RW: Tower Lamp Manual control
    tower_lamp_manual_control = f'{ASTRA_URL}/tower_lamp/control'

    # -- REMOVED --
    # R: Temperature
    temperature = f'{ASTRA_URL}/temperature/fixture/read'
    # RW: Threshold Temperature
    temperature_threshold = f'{ASTRA_URL}/temperature/fixture/threshold'

    # R: Feedback Voltage
    feedback_voltage = f'{ASTRA_URL}/voltage/read'
    # RW: Voltage Threshold
    voltage_threshold = f'{ASTRA_URL}/voltage_threshold'

    door_status = ''
