import subprocess
import platform

def ping_host(host):
    param = "-c" if platform.system().lower() != "windows" else "-n"
    command = ["ping", param, "4", host]

    try:
        result = subprocess.run(command, capture_output=True, text=True)

        if result.returncode == 0:
            print(f"\n{host} is reachable\n")
            print(result.stdout)
        else:
            print(f"{host} is unreachable")

    except Exception as e:
        print("Error:", e)


target = input("Enter IP or Hostname: ")
ping_host(target)
