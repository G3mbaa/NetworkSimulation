import socket
import random
import time

server_addr = ('localhost',10000)

def start_client():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect(server_addr)
        
        for i in range(3):
            seat = str(random.randint(1, 10))
            print(f"Foglalási kísérlet: {seat}")
            
            s.sendall(seat.encode())
            
            data = s.recv(1024).decode()
            seat_num, result = data.split("|")
            
            if result == "sikeres":
                print(f"{seat_num}. hely foglalása SIKERES")
            else:
                print(f"{seat_num}. hely foglalása SIKERTELEN")
            
            wait_time = random.randint(1, 5)
            time.sleep(wait_time)

if __name__ == "__main__":
    start_client()