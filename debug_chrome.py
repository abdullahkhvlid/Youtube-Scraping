# #!/usr/bin/env python3

# import os
# import subprocess
# import sys

# def check_chrome_installation():
#     """Check if Chrome is installed and get version"""
#     print("=== Chrome Installation Check ===")
    
#     # Common Chrome paths
#     chrome_paths = {
#         'Windows': [
#             "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
#             "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe"
#         ],
#         'macOS': [
#             "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
#         ],
#         'Linux': [
#             "/usr/bin/google-chrome",
#             "/usr/bin/chromium-browser",
#             "/usr/bin/google-chrome-stable"
#         ]
#     }
    
#     found_chrome = False
#     for os_name, paths in chrome_paths.items():
#         for path in paths:
#             if os.path.exists(path):
#                 print(f"Found Chrome at: {path}")
#                 found_chrome = True
                
#                 # Try to get Chrome version
#                 try:
#                     if os_name == 'Windows':
#                         result = subprocess.run([path, '--version'], capture_output=True, text=True, timeout=5)
#                     else:
#                         result = subprocess.run([path, '--version'], capture_output=True, text=True, timeout=5)
#                     print(f"   Version: {result.stdout.strip()}")
#                 except Exception as e:
#                     print(f"   Could not get version: {e}")
#                 break
#         if found_chrome:
#             break
    
#     if not found_chrome:
#         print("Chrome not found in common locations")
        
#         # Try to find Chrome via command line
#         try:
#             result = subprocess.run(['chrome', '--version'], capture_output=True, text=True, timeout=5)
#             print(f"Found Chrome via command line: {result.stdout.strip()}")
#             found_chrome = True
#         except:
#             try:
#                 result = subprocess.run(['google-chrome', '--version'], capture_output=True, text=True, timeout=5)
#                 print(f"Found Chrome via command line: {result.stdout.strip()}")
#                 found_chrome = True
#             except:
#                 pass
    
#     return found_chrome

# def test_selenium():
#     """Test selenium installation"""
#     print("\n=== Selenium Test ===")
#     try:
#         from selenium import webdriver
#         from selenium.webdriver.chrome.options import Options
#         print("Selenium imported successfully")
        
#         # Try webdriver-manager
#         try:
#             from webdriver_manager.chrome import ChromeDriverManager
#             from selenium.webdriver.chrome.service import Service
#             print("webdriver-manager imported successfully")
            
#             print("Downloading ChromeDriver...")
#             driver_path = ChromeDriverManager().install()
#             print(f"ChromeDriver downloaded to: {driver_path}")
            
#             # Test basic driver creation
#             print("Testing Chrome driver creation...")
#             chrome_options = Options()
#             chrome_options.add_argument("--headless")
#             chrome_options.add_argument("--no-sandbox")
#             chrome_options.add_argument("--disable-dev-shm-usage")
            
#             service = Service(driver_path)
#             driver = webdriver.Chrome(service=service, options=chrome_options)
#             print("Chrome driver created successfully!")
            
#             # Test basic functionality
#             driver.get("https://www.google.com")
#             title = driver.title
#             print(f"Successfully loaded page. Title: {title}")
            
#             driver.quit()
#             print("All tests passed!")
            
#         except Exception as e:
#             print(f"webdriver-manager test failed: {e}")
#             return False
            
#     except ImportError as e:
#         print(f"Selenium import failed: {e}")
#         return False
#     except Exception as e:
#         print(f"Selenium test failed: {e}")
#         return False
    
#     return True

# def check_system_info():
#     """Check system information"""
#     print("\n=== System Information ===")
#     print(f"Python version: {sys.version}")
#     print(f"Platform: {sys.platform}")
#     print(f"Working directory: {os.getcwd()}")
    
#     # Check if running in virtual environment
#     if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
#         print("Running in virtual environment")
#     else:
#         print("Not running in virtual environment")

# def main():
#     print("Chrome and Selenium Debug Tool")
#     print("=" * 40)
    
#     check_system_info()
#     chrome_found = check_chrome_installation()
    
#     if chrome_found:
#         selenium_works = test_selenium()
#         if selenium_works:
#             print("\n Everything looks good! Your setup should work.")
#         else:
#             print("\n Selenium test failed. Try the troubleshooting steps below.")
#     else:
#         print("\nChrome not found. Please install Google Chrome first.")
    
#     print("\n=== Troubleshooting Steps ===")
#     print("1. Install/Reinstall Chrome: https://www.google.com/chrome/")
#     print("2. Update packages: pip install --upgrade selenium webdriver-manager")
#     print("3. Try running as administrator/sudo")
#     print("4. Close all Chrome instances before running")
#     print("5. Check antivirus software isn't blocking ChromeDriver")

# if __name__ == "__main__":
#     main()