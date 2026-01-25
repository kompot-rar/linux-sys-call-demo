#!/usr/bin/env python3
import time
import os

print(f"PID procesu: {os.getpid()}")
data = []
try:
    while True:
        # Dodajemy 10MB w każdej iteracji
        data.append(' ' * 10**7)
        print(f"Zająłem kolejne 10MB... Łącznie: {len(data) * 10}MB")
        time.sleep(1)
except MemoryError:
    print("Błąd pamięci!")
