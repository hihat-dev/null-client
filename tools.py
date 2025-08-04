import win32gui
import win32ui
import win32con
import win32api
from PIL import Image
import io
import os
import subprocess
import platform
from utils import fm, log_error, log_info

def initialize_capture():
    """Initialize screen capture components"""
    try:
        # Get screen dimensions
        width = win32api.GetSystemMetrics(win32con.SM_CXSCREEN)
        height = win32api.GetSystemMetrics(win32con.SM_CYSCREEN)
        left = 0
        top = 0
        
        # Create device contexts
        hdesktop = win32gui.GetDesktopWindow()
        desktop_dc = win32gui.GetWindowDC(hdesktop)
        img_dc = win32ui.CreateDCFromHandle(desktop_dc)
        mem_dc = img_dc.CreateCompatibleDC()
        
        # Create bitmap
        screenshot = win32ui.CreateBitmap()
        screenshot.CreateCompatibleBitmap(img_dc, width, height)
        mem_dc.SelectObject(screenshot)
        
        log_info(f"Screen capture initialized: {width}x{height}")
        
        return mem_dc, img_dc, screenshot, width, height, left, top
        
    except Exception as e:
        log_error(f"Error initializing capture: {str(e)}")
        return None, None, None, 0, 0, 0, 0

def capture_frame(mem_dc, img_dc, screenshot, width, height, left, top):
    """Capture a single frame from the screen"""
    try:
        # Copy screen to memory DC
        mem_dc.BitBlt((0, 0), (width, height), img_dc, (left, top), win32con.SRCCOPY)
        
        # Get bitmap bits
        bmpinfo = screenshot.GetInfo()
        bmpstr = screenshot.GetBitmapBits(True)
        
        # Create PIL Image
        img = Image.frombuffer(
            'RGB',
            (bmpinfo['bmWidth'], bmpinfo['bmHeight']),
            bmpstr, 'raw', 'BGRX', 0, 1
        )
        
        # Convert to bytes
        img_byte_arr = io.BytesIO()
        img.save(img_byte_arr, format='JPEG', quality=85)
        img_byte_arr = img_byte_arr.getvalue()
        
        return img_byte_arr
        
    except Exception as e:
        log_error(f"Error capturing frame: {str(e)}")
        return b''

def exe(command):
    """Execute system command and return stdout, stderr"""
    try:
        fm(f"Executing command: {command}")
        
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True,
            timeout=30
        )
        
        return result.stdout, result.stderr
        
    except subprocess.TimeoutExpired:
        return "", "Command timed out"
    except Exception as e:
        log_error(f"Error executing command: {str(e)}")
        return "", str(e)

def whoami():
    """Get system information"""
    try:
        username = os.getenv('USERNAME', 'Unknown')
        pc_name = os.getenv('COMPUTERNAME', 'Unknown')
        
        system_info = {
            'type': 'whoami',
            'data': {
                'username': username,
                'pc_name': pc_name,
                'os': platform.system(),
                'os_version': platform.version(),
                'architecture': platform.architecture()[0],
                'processor': platform.processor(),
                'python_version': platform.python_version()
            }
        }
        
        log_info(f"System info: {username}@{pc_name}")
        return system_info
        
    except Exception as e:
        log_error(f"Error getting system info: {str(e)}")
        return {
            'type': 'whoami',
            'data': {
                'username': 'Unknown',
                'pc_name': 'Unknown',
                'error': str(e)
            }
        }

def get_screen_size():
    """Get screen dimensions"""
    try:
        width = win32api.GetSystemMetrics(win32con.SM_CXSCREEN)
        height = win32api.GetSystemMetrics(win32con.SM_CYSCREEN)
        return width, height
    except Exception as e:
        log_error(f"Error getting screen size: {str(e)}")
        return 1920, 1080  # Default fallback