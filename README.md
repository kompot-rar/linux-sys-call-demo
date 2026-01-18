# Linux Process Diagnostics & System Calls Playground

This repository contains a set of vibed simple Python and Bash scripts designed to help understand and practice Linux process management, system call tracing with `strace`, and basic troubleshooting techniques. These scripts are part of a learning journey to become a Junior DevOps Engineer, focusing on deep system understanding.

## Scripts Overview

1.  **`scripts/cpu_hog.py`**
    *   A Python script that generates a high CPU load across all available CPU cores using Python's `multiprocessing` module.
    *   **Purpose:** Useful for simulating system load and practicing process identification using tools like `btop`/`htop` and `ps`.

2.  **`scripts/sys_call_demo.py`**
    *   A Python script that performs a variety of common system-level operations, including file I/O (read/write), simple HTTP requests, and process sleeping.
    *   **Purpose:** Designed to produce a rich `strace` log, demonstrating diverse system calls an application makes during its execution.

3.  **`scripts/trace_cpu_hog_worker.sh`**
    *   A Bash utility script that automates the process of tracing a `cpu_hog.py` worker process using `strace`.
    *   **Purpose:** Demonstrates how to programmatically identify processes, attach `strace` to them, capture system call logs, and manage their lifecycle from a shell script.

## Getting Started

### Prerequisites

*   **Python 3:** Installed on your Linux system.
*   **`strace`:** Linux utility for tracing system calls. Install it using your distribution's package manager (e.g., `sudo pacman -S strace` on Arch Linux).
*   **`btop` / `htop` (optional):** For interactive process monitoring.

### Usage

1.  **Make scripts executable:**
    ```bash
    chmod +x scripts/*.py scripts/*.sh
    ```

2.  **Trace `cpu_hog.py` worker processes:**
    *   This script will launch `cpu_hog.py`, attach `strace` to one of its workers, collect logs for 10 seconds, and then gracefully terminate all related processes.
    *   Run:
        ```bash
        ./scripts/trace_cpu_hog_worker.sh
        ```
    *   Logs will be saved to `scripts/logs/cpu_hog_worker_trace.log`.

3.  **Trace `sys_call_demo.py`:**
    *   This script will execute `sys_call_demo.py` under `strace` control, capturing all its system calls.
    *   Run:
        ```bash
        sudo strace -o scripts/logs/sys_call_demo_trace.log -T -tt -s 200 python scripts/sys_call_demo.py
        ```
    *   Logs will be saved to `scripts/logs/sys_call_demo_trace.log`.

## Learning Points

These scripts and accompanying `strace` logs provide insights into:

*   **Linux Process Management:** How processes are spawned, managed, and terminated.
*   **Inter-Process Communication (IPC):** Mechanisms like `futex` and `/dev/shm` used by `multiprocessing`.
*   **System Calls:** The fundamental interface between user-space applications and the Linux kernel.
*   **`strace` Utility:** Its power in diagnosing application behavior and system-level interactions.
*   **Bash Scripting for Automation:** Combining Linux utilities for advanced diagnostics.

Enjoy exploring the inner workings of your Linux system!
