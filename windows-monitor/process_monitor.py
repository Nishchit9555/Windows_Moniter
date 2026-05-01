import psutil

def get_all_processes():
    processes = []

    for proc in psutil.process_iter(['pid', 'ppid', 'name', 'exe']):
        try:
            processes.append(proc.info)
        except:
            continue

    return processes