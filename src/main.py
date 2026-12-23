import platform
import psutil


def system_info():
    print("=" * 35)
    print("       SENTINEL SECURITY")
    print("=" * 35)
    print(f"Sistema: {platform.system()}")
    print(f"Versão: {platform.release()}")
    print(f"CPU: {psutil.cpu_percent(interval=1)}%")
    print(f"RAM: {psutil.virtual_memory().percent}%")


def process_monitor():
    print("\n=== TOP 10 PROCESSOS (RAM) ===")
    processes = []

    for process in psutil.process_iter(["pid", "name", "memory_percent"]):
        processes.append(process.info)

    processes.sort(key=lambda p: p["memory_percent"] or 0, reverse=True)

    for p in processes[:10]:
        ram = p["memory_percent"] or 0
        print(f"PID: {p['pid']} | Nome: {p['name']} | RAM: {ram:.2f}%")


if __name__ == "__main__":
    system_info()
    process_monitor()
