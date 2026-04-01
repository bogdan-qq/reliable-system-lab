import datetime

def write_log():
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("system.log", "a", encoding="utf-8") as log_file:
        log_file.write(f"System started at [{timestamp}]\n")

if __name__ == "__main__":
    print("System OK")
    write_log()