import datetime

def fm(message, level="INFO"):
    """Format message with timestamp and level"""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] [{level}] {message}")
    return f"[{timestamp}] [{level}] {message}"

def log_info(message):
    return fm(message, "INFO")

def log_error(message):
    return fm(message, "ERROR")

def log_warning(message):
    return fm(message, "WARNING")

def log_debug(message):
    return fm(message, "DEBUG")