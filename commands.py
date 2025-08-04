import subprocess
import os
import pyautogui
import time
from utils import fm, log_error, log_info
from datetime import datetime

# Configurar PyAutoGUI
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.1

def cmd_handler(data):
    """Handle command execution"""
    try:
        cmd_name = data.get('cmdName', '')
        cmd_args = data.get('args', [])
        
        fm(f"Executing command: {cmd_name} with args: {cmd_args}")
        
        if cmd_name == 'dir' or cmd_name == 'ls':
            return list_directory(cmd_args[0] if cmd_args else '.')
        elif cmd_name == 'pwd':
            return os.getcwd()
        elif cmd_name == 'cd':
            if cmd_args:
                try:
                    os.chdir(cmd_args[0])
                    return f"Changed directory to: {os.getcwd()}"
                except Exception as e:
                    return f"Error changing directory: {str(e)}"
        else:
            # Execute system command
            result = subprocess.run([cmd_name] + cmd_args, 
                                  capture_output=True, 
                                  text=True, 
                                  timeout=30)
            return result.stdout if result.stdout else result.stderr
            
    except Exception as e:
        log_error(f"Error in cmd_handler: {str(e)}")
        return False

def key_interpreter(data):
    """Interpret and execute keyboard actions"""
    try:
        key = data.get('key', '')
        action = data.get('action', 'press')
        
        fm(f"Key action: {action} key: {key}")
        
        if action == 'press':
            pyautogui.press(key)
        elif action == 'keyDown':
            pyautogui.keyDown(key)
        elif action == 'keyUp':
            pyautogui.keyUp(key)
        elif action == 'hotkey':
            keys = data.get('keys', [])
            pyautogui.hotkey(*keys)
        elif action == 'type':
            text = data.get('text', '')
            pyautogui.write(text)
            
        return True
    except Exception as e:
        log_error(f"Error in key_interpreter: {str(e)}")
        return False

def click_interpreter(data):
    """Interpret and execute mouse click actions"""
    try:
        x = data.get('x', 0)
        y = data.get('y', 0)
        button = data.get('button', 'left')
        clicks = data.get('clicks', 1)
        
        fm(f"Mouse click: {button} at ({x}, {y}) clicks: {clicks}")
        
        pyautogui.click(x, y, clicks=clicks, button=button)
        return True
    except Exception as e:
        log_error(f"Error in click_interpreter: {str(e)}")
        return False

def scroll_interpreter(data):
    """Interpret and execute scroll actions"""
    try:
        x = data.get('x', 0)
        y = data.get('y', 0)
        clicks = data.get('clicks', 1)
        
        fm(f"Scroll at ({x}, {y}) clicks: {clicks}")
        
        pyautogui.scroll(clicks, x=x, y=y)
        return True
    except Exception as e:
        log_error(f"Error in scroll_interpreter: {str(e)}")
        return False

def list_directory(path='.'):
    """List directory contents"""
    try:
        items = []
        for item in os.listdir(path):
            item_path = os.path.join(path, item)
            is_dir = os.path.isdir(item_path)
            size = os.path.getsize(item_path) if not is_dir else 0
            modified = datetime.fromtimestamp(os.path.getmtime(item_path))
            
            items.append({
                'name': item,
                'is_directory': is_dir,
                'size': size,
                'modified': modified.isoformat()
            })
        
        return items
    except Exception as e:
        log_error(f"Error listing directory: {str(e)}")
        return []

def list_directory_info(directory, back=False):
    """Get detailed directory information"""
    try:
        if back:
            directory = os.path.dirname(directory)
        
        if not os.path.exists(directory):
            return {
                'permission_err': True,
                'error': 'Directory does not exist'
            }
        
        if not os.access(directory, os.R_OK):
            return {
                'permission_err': True,
                'error': 'Permission denied'
            }
        
        items = []
        try:
            for item in os.listdir(directory):
                item_path = os.path.join(directory, item)
                try:
                    stat = os.stat(item_path)
                    is_dir = os.path.isdir(item_path)
                    
                    items.append({
                        'name': item,
                        'is_directory': is_dir,
                        'size': stat.st_size if not is_dir else 0,
                        'modified': datetime.fromtimestamp(stat.st_mtime).isoformat(),
                        'permissions': oct(stat.st_mode)[-3:],
                        'path': item_path
                    })
                except (OSError, IOError):
                    continue
                    
        except PermissionError:
            return {
                'permission_err': True,
                'error': 'Permission denied to list directory contents'
            }
        
        return {
            'permission_err': False,
            'directory': directory,
            'items': items,
            'parent': os.path.dirname(directory) if directory != os.path.dirname(directory) else None
        }
        
    except Exception as e:
        log_error(f"Error in list_directory_info: {str(e)}")
        return {
            'permission_err': True,
            'error': str(e)
        }