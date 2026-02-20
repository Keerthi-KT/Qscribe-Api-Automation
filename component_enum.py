"""Module which contains the Enum Terms"""


class SYSTEM:
    ASTRA = 'ASTRA'
    JUPITER = 'JUPITER'
    NEPTUNE = 'NEPTUNE'


class Icons:
    """Reflex Inbuilt Icons"""
    CELL_ON = 'battery-charging'
    CELL_OFF = 'battery'
    TEMPERATURE = 'thermometer'
    PRESSURE = 'gauge'
    DOOR_OPEN = 'door-open'
    DOOR_CLOSE = 'door-closed'
    LOCK = 'lock'
    UNLOCK = 'lock-open'
    VOLTAGE = 'zap'
    FEEDBACK_VOLTAGE = 'plug-zap'
    CURRENT = 'activity'
    LEAK = 'droplet'
    NO_LEAK = 'droplet_off'
    COOL_ON = 'thermometer_snowflake'
    SUPPLY = 'move-down-right'
    RETURN = 'move-up-right'
    FLOW = 'dam'
    UP = 'chevrons_up'
    DOWN = 'chevrons_down'
    CPU = 'cpu'
    CCTV = 'cctv'
    SETTINGS = 'settings'
    DOWNLOAD = 'download'
    SETTINGS_2 = 'settings_2'
    MENU = 'menu'
    TRIANGLE_ALERT = 'triangle_alert'
    X = 'X'
    TICK = 'check'
    EDIT = 'pencil'
    FAN = 'fan'
    LOAD_AND_ENGAGE = 'hard_drive_upload'
    DISENGAGE_AND_EJECT = 'hard_drive_download'
    POWER_ON = 'power'
    POWER_OFF = 'power_off'
    CONTACTOR_ON = 'circuit_board'
    CONTACTOR_OFF = 'square_dashed'
    MONITOR_ON = 'monitor_cog'
    MONITOR_OFF = 'monitor_off'
    INFO = 'info'


class Units:
    """Measurement Units"""
    VOLTAGE = 'V'
    CURRENT = 'A'
    FLOW = 'L/min'
    TEMPERATURE = '°C'
    PRESSURE = 'PSI'
    SPEED = 'RPM'


class Status:
    """Status Text"""
    ON = 'On'
    OFF = 'Off'
    OPENED = 'Opened'
    CLOSED = 'Closed'
    DOCKED = 'Docked'
    UNDOCKED = 'Undocked'
    LOAD = 'Load'
    EJECT = 'Eject'
    LOADED = 'Loaded'
    EJECTED = 'Ejected'
    ENGAGE = 'Engage'
    DISENGAGE = 'Disengage'
    ENGAGED = 'Engaged'
    DISENGAGED = 'Disengaged'
    NO_LEAK = 'No Leak'
    LEAKING = 'Leaking'
    NORMAL = 'Normal'
    WARNING = 'Warning'
    CRITICAL = 'Critical'
    OPEN = 'OPEN'
    CLOSE = 'CLOSE'
    LOAD_AND_ENGAGE = 'Load & Engage'
    DISENGAGE_AND_EJECT = 'Disengage & Eject'
    UP = 'Up'
    DOWN = 'Down'
    LOCKED = 'Locked'
    UNLOCKED = 'Unlocked'
    LOCK = 'Lock'
    UNLOCK = 'Unlock'
    ENABLE = 'Enable'
    DISABLE = 'Disable'


class NeptuneHeaders:
    """Class to maintain the Headers and Sub-headers"""
    # TITLE BAR
    NEPTUNE_MANAGER = 'Neptune Manager'
    SYSTEM_STATUS = 'System Status'

    # HEADERS
    CELL_STATUS = 'Cell Status'
    RACK_TEMPERATURE_STATUS = 'Rack Temperature Sensors Status'
    MANIFOLD_COOLANT_STATUS = 'Manifold Coolant Status'

    # SUB-HEADERS
    CELL_CONTROLS = 'Cell Controls'
    CELL_SENSORS = 'Sensors'
    CELL_CURRENT_AND_VOLTAGE = 'Cell Current & Voltage Status'
    CELL_TEMPERATURE_STATUS = 'Cell Temperature Sensor Status'
    CELL_COOLANT_STATUS = 'Cell Manifold Coolant Status'
    CELL_SITE_STATUS = 'Cell Site Status'


class CommonHeaders:
    # UI Headers
    JUPITER_MANAGER = 'Jupiter Manager'
    ASTRA_MANAGER = 'Astra Manager'
    TEMPERATURE = 'Temperatures'
    FAN_SPEED = 'Heat Sink Fan Speeds'
    SYSTEM_STATUS = 'System Status'
    EMO_STATUS = 'EMO Status'
    CONTROLS = 'Controls'
    SENSORS = 'Sensors'

    # Controls
    CONTACTOR = 'Contactor'
    MONITOR = 'Monitor'
    UPSTAIRS_ACTUATION = 'Press Plate Actuation'
    DOWNSTAIRS_ACTUATION = 'BON Actuation'
    Z_ACTUATION = 'Z Actuation'
    TRAY_LOCK = 'Tray Lock'
    ACTIVE_COOLING = 'Active Cooling'

    # SENSORS
    POWER_SUPPLY = 'Remote Power'
    DOOR_STATUS = 'Door Status'
    DOCK_STATUS = 'Dock Status'

    # Current & Voltage Controls
    CURRENT_AND_VOLTAGE = 'Current & Voltage Status'
    PSU_VOLTAGE = 'DUT Voltage'
    PSU_CURRENT = 'Max PSU Current'
    FEEDBACK_VOLTAGE = 'Feedback Voltage'

    RACK_STATUS = 'Rack Status'
    MANIFOLD_STATUS = 'Manifold Status'


class CalibrationSettings:

    # 1 Headers
    RACK = 'Rack'
    MANIFOLD = 'Manifold'
    CELL = "Cell"
    CELL_MANIFOLD_COOLANT = 'Cell Manifold Coolant'
    CELL_SITE_COOLANT = 'Cell Site Coolant'

    # 2 Headers
    SUPPLY_TEMPERATURE = 'Supply Temperature'
    RETURN_TEMPERATURE = 'Return Temperature'
    PRESSURE_ALERT = 'Pressure Alert'
    PRESSURE_DIFF_ALERT = 'Pressure Differential Alert'
    FLOW = 'Coolant Flow'

    # 3 Headers
    MIN_THRESHOLD_TEMPERATURE = 'Min Threshold Temperature'
    MAX_THRESHOLD_TEMPERATURE = 'Max Threshold Temperature'
    MIN_THRESHOLD_FLOW = 'Min Threshold Flow'
    MAX_THRESHOLD_FLOW = 'Max Threshold Flow'
    MIN_THRESHOLD_PRESSURE = 'Min Threshold Pressure'
    MAX_THRESHOLD_PRESSURE = 'Max Threshold Pressure'
    MIN_VOLTAGE = 'Min Voltage'
    MAX_VOLTAGE = 'Max Voltage'


class UserManual:
    """User Manual"""
    NEPTUNE_USER_MANUAL = ''
    ASTRA_USER_MANUAL = 'Astra Manual.pdf'
    JUPITER_USER_MANUAL = 'Jupiter Manual.pdf'


class SideBar:
    SETTINGS = 'Settings'
    USER_MANUAL = 'User Manual'
    DEVICE_INFO = 'Device Info'


class DeviceInfo:
    """Device Info Headers"""
    MANUFACTURER = 'Manufacturer'
    FIRMWARE_VERSION = 'Firmware Version'
    FRONTEND_VERSION = 'Frontend Service Version'
    BACKEND_VERSION = 'Backend Service Version'


class Support:
    ANORA_WEB_PAGE = 'https://anoralabs.com/'
    ANORA_MAIL_ID = ''
    CONTACT = 'Contact Support:'
