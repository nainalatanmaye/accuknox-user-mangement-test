import psutil

cpu = psutil.cpu_percent()
ram = psutil.virtual_memory().percent
disk = psutil.disk_usage('/').percent

print(f"CPU: {cpu}% | RAM: {ram}% | Disk: {disk}%")

if cpu > 80 or ram > 80 or disk > 80:
    print("⚠️ Warning: System resource usage is high!")
