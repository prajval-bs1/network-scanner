import subprocess

target = input("Enter IP or Network: ")

print("\n1. Host Discovery")
print("2. Port Scan (1-1000)")
print("3. Custom Port Scan")
print("4. Service Detection")
print("5. OS Detection")

choice = input("Select option: ")

if choice == "1":
    cmd = ["nmap", "-sn", target]

elif choice == "2":
    cmd = ["nmap", "-p", "1-1000", target]

elif choice == "3":
    ports = input("Enter ports (example 80,443): ")
    cmd = ["nmap", "-p", ports, target]

elif choice == "4":
    cmd = ["nmap", "-sV", target]

elif choice == "5":
    cmd = ["nmap", "-O", target]

else:
    print("Invalid choice")
    exit()

result = subprocess.run(cmd, capture_output=True, text=True)
print(result.stdout)
