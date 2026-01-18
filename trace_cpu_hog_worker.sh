#!/bin/bash

# Name of the CPU hogging script
CPU_HOG_SCRIPT="cpu_hog.py"
PYTHON_CMD="python" # Using 'python'
LOG_DIR="logs" # Directory for logs
LOG_FILE_PATH="$LOG_DIR/cpu_hog_worker_trace.log" # New, correct path for the log

# Function to clean up cpu_hog.py and strace processes, in case of error
cleanup_all_hogs() {
    echo "Performing cleanup: Killing all $CPU_HOG_SCRIPT and strace processes if still running (SIGKILL)."
    pkill -SIGKILL -f "$PYTHON_CMD $CPU_HOG_SCRIPT" 2>/dev/null
    pkill -SIGKILL -f "strace -f $PYTHON_CMD $CPU_HOG_SCRIPT" 2>/dev/null
}

# Set trap for EXIT, INT, TERM signals to ensure cleanup
trap cleanup_all_hogs EXIT INT TERM

# Ensure the log directory exists
mkdir -p "$LOG_DIR"

# 1. Always clean up before starting to ensure a clean environment
echo "Killing all previous $CPU_HOG_SCRIPT and strace processes to ensure a clean environment."
cleanup_all_hogs
sleep 1 # Give time for cleanup

echo "Starting $CPU_HOG_SCRIPT under strace -f. Logs will go to $LOG_FILE_PATH"

# 2. We start cpu_hog.py directly under strace -f control
# strace -f follows child processes
# strace -o saves output to file
# strace -T, -tt, -s 200 are log formatting options
# We use '&' at the end to manage it from the bash script
sudo strace -f -o "$LOG_FILE_PATH" -T -tt -s 200 $PYTHON_CMD $CPU_HOG_SCRIPT &
STRACE_PARENT_PID=$! # Store PID of the main strace process

echo "strace launched (PID: $STRACE_PARENT_PID). Tracing will last for 15 seconds."

# 3. Wait for data collection
sleep 15

# 4. Terminate the main strace process (and thus cpu_hog.py and its workers)
echo "Tracing complete. Sending SIGTERM to main strace process (PID $STRACE_PARENT_PID)."
sudo kill -SIGTERM $STRACE_PARENT_PID

# 5. Wait for all processes to fully terminate
echo "Waiting for all processes to terminate..."
wait $STRACE_PARENT_PID 2>/dev/null # Wait for strace to exit

echo "Tracing finished. strace log saved to $LOG_FILE_PATH"

# Re-run cleanup at the end to ensure nothing is left behind
cleanup_all_hogs


