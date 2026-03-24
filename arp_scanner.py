import subprocess

def get_arp():
    try:
        result = subprocess.run(["arp", "-a"], capture_output=True, text=True)
        print("\nARP TABLE\n")
        print(result.stdout)
    except Exception as e:
        print("Error:", e)

get_arp()
