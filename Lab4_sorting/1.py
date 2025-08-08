import numpy as np

# Define parameters
T = 4  # period
x0 = 4  # amplitude during 0 <= t < 2
true_power = 8  # true power computed earlier
tolerance = 0.01 * true_power  # 1% of the true power

# Function to compute Fourier coefficient c_k
def compute_ck(k):
    if k == 0:
        return 2  # DC component
    else:
        return (1 - np.exp(-1j * k * np.pi)) / (1j * k * np.pi)

# Initialize variables
partial_sum = 2  # Start with the DC component, which is c_0 = 2^2 = 4
k = 1  # Start with the first harmonic

# Loop to calculate the sum of coefficients until convergence is reached
while True:
    partial_sum += abs(compute_ck(k))**2 + abs(compute_ck(-k))**2  # Add both positive and negative k terms
    if partial_sum >= true_power - tolerance:  # Check if sum is within tolerance
        print(f"Convergence reached with k = {k}")
        break
    k += 1  # Increment to calculate the next harmonic