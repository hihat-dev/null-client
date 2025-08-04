import subprocess
import sys
import os

def install_package(package):
    """Install a package using pip"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f"✅ {package} installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing {package}: {e}")
        return False

def main():
    print("🚀 Installing dependencies for Remote Control System...")
    print("=" * 50)
    
    # Read requirements
    if os.path.exists("requirements.txt"):
        with open("requirements.txt", "r") as f:
            packages = [line.strip() for line in f if line.strip() and not line.startswith("#")]
    else:
        packages = [
            "python-socketio[client]==5.10.0",
            "pyautogui==0.9.54", 
            "pillow==10.1.0",
            "pywin32==306"
        ]
    
    success_count = 0
    total_packages = len(packages)
    
    for package in packages:
        print(f"\n📦 Installing {package}...")
        if install_package(package):
            success_count += 1
    
    print("\n" + "=" * 50)
    print(f"✅ Installation complete: {success_count}/{total_packages} packages installed successfully")
    
    if success_count == total_packages:
        print("🎉 All dependencies installed! You can now run: python main.py")
    else:
        print("⚠️  Some packages failed to install. Please check the errors above.")

if __name__ == "__main__":
    main()