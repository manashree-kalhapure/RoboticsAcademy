import time
from datetime import datetime

# Global variable to store timestamp of the last successful 'tick'
# this allows the function to track elapsed time between loop iterations.
start_time_internal_freq_control = None


def tick(ideal_cycle: int = 50):
    """
    Syncs the loop execution to a fixed rate (Hz).

    Calculates the time delta since the last call and sleeps if the loop is 
    running faster than the target 'ideal_cycle'. Critical for stable PID 
    control and sensor sampling in Gazebo/Real robots.

    Args:
    ideal_cycle (int): Target frequency in Hz. Default is 50Hz (20ms).
"""
    
    global start_time_internal_freq_control
    finish_time = datetime.now()
    
    #Calculate the ideal duration of one cycle in milliseconds (e.g., 1000/50 = 20ms)
    ideal_ms = 1000 / ideal_cycle

# Initialize the reference time on the very first call of the function
    if start_time_internal_freq_control is None:
        start_time_internal_freq_control = finish_time
        return

# Calculate elapsed time(dt) since last tick in milliseconds
    dt = finish_time - start_time_internal_freq_control
    ms = (dt.days * 24 * 60 * 60 + dt.seconds) * 1000 + dt.microseconds / 1000.0

# If the execution is done faster than the ideal cycle, sleep for the difference
    if ms < ideal_ms:
        time.sleep((ideal_ms - ms) / 1000.0)

# Update the global reference time to the current timestamp for the next cycle 
    start_time_internal_freq_control = finish_time
