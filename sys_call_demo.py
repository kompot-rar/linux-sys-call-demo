import math
import sys
import time
import os
from multiprocessing import Pool

def calculate_pi(iterations):
    # This function is CPU-intensive
    res = 0.0
    for i in range(iterations):
        res += (1.0 / (i * 2 + 1)) if i % 2 == 0 else (-1.0 / (i * 2 + 1))
    return res * 4

def worker_function(dummy_arg):
    """Worker function to run CPU-intensive task."""
    iterations_per_run = 1000 # Adjust for granularity
    # Keep the worker busy for a while
    start_time_worker = time.time()
    # Let workers run until the main process terminates them or after a shorter period
    # To avoid workers outliving the main script's intended run time
    while time.time() - start_time_worker < 30: # Max 30s per worker, main script will terminate pool earlier
        calculate_pi(iterations_per_run)
    return "Worker finished"

if __name__ == "__main__":
    print("--- Starting Multi-Core CPU Hog script ---")
    
    num_cores = os.cpu_count()
    if num_cores is None:
        print("Could not determine number of CPU cores, defaulting to 2.", file=sys.stderr)
        num_cores = 2
    
    print(f"Detected {num_cores} CPU cores. Spawning {num_cores} processes.")

    # Create a pool of worker processes
    with Pool(num_cores) as pool:
        print(f"CPU hogging for up to 35 seconds...") # Zmieniono komunikat
        
        start_time_main = time.time()
        results = []
        # Main script runs for max 35 minutes
        while time.time() - start_time_main < 35: # Zmieniono na 35 sekund
            # Run the worker_function on all cores
            # We map over a list of dummy arguments to ensure all workers are busy
            _ = pool.map(worker_function, [None] * num_cores)
            
            # Small sleep to allow btop to refresh and not flood the console with prints if workers are too fast
            time.sleep(0.1) 
            
        print("--- Multi-Core CPU Hog script finished ---")
