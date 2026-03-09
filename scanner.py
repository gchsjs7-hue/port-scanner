import socket

target = input("Enter target IP: ")

print("Scanning target:", target)
print("---------------------------")

for port in range(1,1025):
    print("Checking port:", port)

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket.setdefaulttimeout(0.5)

    result = s.connect_ex((target, port))

    if result == 0:
        print("Port", port, "is OPEN")

    s.close()

