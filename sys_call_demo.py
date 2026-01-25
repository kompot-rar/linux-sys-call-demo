#!/usr/bin/env python3
import os
import socket
import time

"""
Demo script for learning 'strace' tool.
Performs simple I/O and network operations to generate
readable system calls (syscalls).

Expected syscalls:
- openat, write, read, close, unlink (Files)
- socket, connect, sendto (Network)
- nanosleep (Delays)
"""

def demo_file_io():
    filename = "strace_demo_artifact.txt"
    print(f"\n--- [PID {os.getpid()}] FILE I/O: Create, Write, Read, Delete ---")
    
    # SYSCALL: openat(AT_FDCWD, "strace_demo_artifact.txt", O_WRONLY|O_CREAT|O_TRUNC...)
    # SYSCALL: write(...)
    print(f"-> Writing data to {filename}...")
    with open(filename, "w") as f:
        f.write("This is a test entry for strace.\n" * 10)
    
    # SYSCALL: openat(..., O_RDONLY...)
    # SYSCALL: read(...)
    print(f"-> Reading data from {filename}...")
    with open(filename, "r") as f:
        _ = f.read()
        
    # SYSCALL: unlink(...)
    print(f"-> Deleting file {filename}...")
    os.remove(filename)

def demo_network():
    print(f"\n--- [PID {os.getpid()}] NETWORK: Socket, Connect, Send ---")
    host = "8.8.8.8" # Google DNS
    port = 53
    
    # SYSCALL: socket(AF_INET, SOCK_DGRAM, IPPROTO_IP)
    print(f"-> Opening UDP socket...")
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    
    try:
        # SYSCALL: connect(...)
        print(f"-> Connecting to {host}:{port}...")
        sock.connect((host, port))
        
        # SYSCALL: sendto(...)
        print(f"-> Sending empty packet...")
        sock.send(b"\x00")
    except Exception as e:
        print(f"Network error (normal in offline mode): {e}")
    finally:
        # SYSCALL: close(...)
        print(f"-> Closing socket.")
        sock.close()

if __name__ == "__main__":
    print(f"Starting sys_call_demo. PID: {os.getpid()}")
    # SYSCALL: nanosleep
    time.sleep(1) 
    
    demo_file_io()
    time.sleep(0.5)
    demo_network()
    
    print("\nEnd of demonstration.")
