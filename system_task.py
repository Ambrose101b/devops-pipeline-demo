import subprocess
import platform

def run_system_check():
    print(f"--- System Health Check on {platform.node()} ---")
    
    # 1. Checking disk space using the Linux 'df' command
    print("\n[ Disk Usage ]")
    disk_check = subprocess.run(['df', '-h', '/'], capture_output=True, text=True)
    print(disk_check.stdout)

    # 2. Checking memory usage using the Linux 'free' command
    print("[ Memory Usage ]")
    mem_check = subprocess.run(['free', '-m'], capture_output=True, text=True)
    print(mem_check.stdout)

if __name__ == "__main__":
    print("Initiating system task...\n")
    run_system_check()
    print("System task completed successfully.")