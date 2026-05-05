import socket
import json
import threading

server_addr = ('', 10000)

lock = threading.Lock()

def load_seats():
    with open("data.json", "r") as f:
        return json.load(f)

def save_seats(seats):
    with open("data.json", "w") as f:
        json.dump(seats, f, indent=4)

def handle_client(conn, addr):
    print(f"Kapcsolódott: {addr}")
    
    while True:
        data = conn.recv(1024)
        if not data:
            break
        
        seat_number = data.decode().strip()
        
        with lock:
            seats = load_seats()
            
            if seat_number in seats and seats[seat_number] == "szabad":
                seats[seat_number] = "foglalt"
                save_seats(seats)
                print(f"Foglalás történt: {seat_number}")
                response = f"{seat_number}|sikeres"
            else:
                print(f"Foglalás sikertelen: {seat_number}")
                response = f"{seat_number}|sikertelen"
        
        conn.sendall(response.encode())

    conn.close()
    print(f"Kapcsolat bontva: {addr}")

def start_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind(server_addr)
        s.listen(1)
        print("Szerver elindult...")
        
        while True:
            conn, addr = s.accept()
            thread = threading.Thread(target=handle_client, args=(conn, addr))
            thread.start()

if __name__ == "__main__":
    start_server()