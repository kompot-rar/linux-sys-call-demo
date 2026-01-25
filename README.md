# Linux Process Diagnostics & System Calls Playground

This repository contains a set of simple Python and Bash scripts designed to help understand and practice Linux process management, system call tracing with `strace`, and basic troubleshooting techniques. These scripts are part of a learning journey to become a Junior DevOps Engineer, focusing on deep system understanding.

## Scripts Overview

1.  **`cpu_hog.py`**
    *   A Python script that generates a high CPU load across all available CPU cores using Python's `multiprocessing` module.
    *   **Purpose:** Useful for simulating system load and practicing process identification using tools like `btop`/`htop` and `ps`.

2.  **`ram_hog.py`**
    *   A Python script that simulates a memory leak by continuously allocating memory (10MB chunks) until the system runs out of RAM or hits a `MemoryError`.
    *   **Purpose:** demonstrate OOM (Out Of Memory) situations and memory management monitoring.

3.  **`sys_call_demo.py`**
    *   A Python script that performs a variety of common system-level operations, including file I/O (read/write), UDP network socket operations, and process sleeping.
    *   **Purpose:** Designed to produce a rich `strace` log, demonstrating diverse system calls an application makes during its execution.

4.  **`trace_cpu_hog_worker.sh`**
    *   A Bash utility script that automates the process of running `cpu_hog.py` under `strace` to trace it and its worker processes.
    *   **Purpose:** Demonstrates how to use `strace -f` to follow child processes (`fork`/`exec`), capture system call logs, and manage the lifecycle of the traced application.

## Getting Started

### Prerequisites

*   **Python 3:** Installed on your Linux system.
*   **`strace`:** Linux utility for tracing system calls. Install it using your distribution's package manager (e.g., `sudo apt install strace` or `sudo pacman -S strace`).
*   **`btop` / `htop` (optional):** For interactive process monitoring.

### Usage

1.  **Make scripts executable:**
    ```bash
    chmod +x *.py *.sh
    ```

2.  **Trace `cpu_hog.py` processes:**
    *   This script will launch `cpu_hog.py` under `strace`, capturing logs for 15 seconds, and then gracefully terminate all related processes.
    *   Run:
        ```bash
        ./trace_cpu_hog_worker.sh
        ```
    *   Logs will be saved to `logs/cpu_hog_worker_trace.log`.

3.  **Trace `sys_call_demo.py`:**
    *   This script will execute `sys_call_demo.py` under `strace` control, capturing all its system calls.
    *   Run:
        ```bash
        sudo strace -o logs/sys_call_demo_trace.log -T -tt -s 200 python sys_call_demo.py
        ```
    *   Logs will be saved to `logs/sys_call_demo_trace.log`.

4.  **Run `ram_hog.py` (Caution!):**
    *   **Warning:** This script will consume available RAM rapidly. Use with caution.
    *   Run:
        ```bash
        python ram_hog.py
        ```

## Learning Points

These scripts and accompanying `strace` logs provide insights into:

*   **Linux Process Management:** How processes are spawned, managed, and terminated.
*   **Inter-Process Communication (IPC):** Mechanisms like `futex` and `/dev/shm` used by `multiprocessing`.
*   **System Calls:** The fundamental interface between user-space applications and the Linux kernel.
*   **`strace` Utility:** Its power in diagnosing application behavior and system-level interactions.
*   **Bash Scripting for Automation:** Combining Linux utilities for advanced diagnostics.

Enjoy exploring the inner workings of your Linux system!
