import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import tkinter as tk
from tkinter import filedialog, messagebox
import json
import sys
from scipy.stats import weibull_min

# ✅ Define Component Base Failure Rates (All Electronics Components Covered)
FIDES_BASE_FAILURE_RATES = {
    "Resistors": 0.010, "Capacitors": 0.012, "Inductors": 0.008, "Crystals & Oscillators": 0.007,
    "Diodes": 0.005, "Microcontrollers": 0.020, "Processors": 0.070, "Memory": 0.040, "Analog ICs": 0.015,
    "DC-DC Converters": 0.020, "Voltage Regulators": 0.025, "Power ICs": 0.040, "RF Components": 0.030,
    "Optocouplers": 0.020, "LEDs": 0.010, "Photo Diodes": 0.015, "Relays": 0.070, "Connectors": 0.030,
    "Fuses": 0.015, "Switches": 0.020, "Transformers": 0.018, "Batteries": 0.050, "Power Modules": 0.030,
    "Motors": 0.050, "PCBs": 0.015, "Wires & Cables": 0.020, "Busbars": 0.020,
}

# ✅ Component Grade Multipliers (Retained from v2.7)
COMPONENT_GRADE_MULTIPLIERS = {
    "Consumer Grade": 1.5,
    "Industrial Grade": 1.2,
    "Automotive Grade": 1.0,
    "Enhanced Plastic Grade": 0.9,
    "Military Grade": 0.7,
    "Space Grade": 0.6,
    "Radiation-Hardened": 0.5,
}

# ✅ Monte Carlo & Weibull Analysis (Retained & Now Plotted)
def monte_carlo_failure_simulation(failure_rate, num_samples=10000):
    return weibull_min.rvs(1.5, scale=1/failure_rate, size=num_samples)

def weibull_failure_distribution(failure_rate, time_points):
    shape_factor = 1.5
    scale_factor = 1 / failure_rate
    return weibull_min.cdf(time_points, shape_factor, scale=scale_factor)

# ✅ Arrhenius Failure Rate Calculation (Retained)
def arrhenius_failure_rate(base_failure_rate, activation_energy, temperature_kelvin):
    boltzmann_constant = 8.617333262e-5
    return base_failure_rate * np.exp(-activation_energy / (boltzmann_constant * temperature_kelvin))

# ✅ Bayesian Failure Rate Update (Retained)
def bayesian_failure_rate_update(prior_failure_rate, observed_failures, total_test_hours):
    return (prior_failure_rate * total_test_hours + observed_failures) / (total_test_hours + 1)

# ✅ Plotting Functions for All Graph Outputs
def plot_reliability(df, filename="reliability_plot.png"):
    """Plots and saves the reliability distribution."""
    plt.figure(figsize=(10, 5))
    plt.hist(df["Reliability"], bins=20, alpha=0.7, color="blue")
    plt.xlabel("Reliability")
    plt.ylabel("Frequency")
    plt.title("Reliability Distribution of Components")
    plt.grid(True)
    plt.savefig(filename)
    plt.show()

def plot_failure_rate_distribution(df, filename="failure_rate_plot.png"):
    """Plots and saves the failure rate distribution."""
    plt.figure(figsize=(10, 5))
    plt.hist(df["Final Failure Rate"], bins=20, alpha=0.7, color="red")
    plt.xlabel("Failure Rate (Failures/Million Hours)")
    plt.ylabel("Frequency")
    plt.title("Failure Rate Distribution of Components")
    plt.grid(True)
    plt.savefig(filename)
    plt.show()

def plot_monte_carlo_simulation(df, filename="monte_carlo_plot.png"):
    """Runs and plots Monte Carlo failure simulations."""
    sample_failure_rates = monte_carlo_failure_simulation(df["Final Failure Rate"].mean(), 10000)
    plt.figure(figsize=(10, 5))
    plt.hist(sample_failure_rates, bins=50, alpha=0.7, color="green")
    plt.xlabel("Simulated Failure Rate")
    plt.ylabel("Frequency")
    plt.title("Monte Carlo Failure Rate Simulation")
    plt.grid(True)
    plt.savefig(filename)
    plt.show()

def plot_weibull_distribution(df, filename="weibull_plot.png"):
    """Plots Weibull failure distribution curve."""
    time_points = np.linspace(0, 100000, 100)
    weibull_cdf = weibull_failure_distribution(df["Final Failure Rate"].mean(), time_points)
    plt.figure(figsize=(10, 5))
    plt.plot(time_points, weibull_cdf, color="purple")
    plt.xlabel("Time (Hours)")
    plt.ylabel("Cumulative Failure Probability")
    plt.title("Weibull Failure Distribution")
    plt.grid(True)
    plt.savefig(filename)
    plt.show()

# ✅ Fault Tree Analysis (Retained)
def fault_tree_analysis(component_failures):
    return np.prod([1 - failure for failure in component_failures])

# ✅ BOM File Handling (Retained)
def load_bom(file_path):
    if file_path.endswith(".xlsx"):
        return pd.read_excel(file_path)
    elif file_path.endswith(".csv"):
        return pd.read_csv(file_path)
    else:
        print("Error: Unsupported BOM file format.")
        sys.exit(1)

# ✅ Calculate Failure Rates (Retained with Component Grade Impact)
def calculate_failure_rates(row, mission_duration):
    base_failure_rate = FIDES_BASE_FAILURE_RATES.get(row["Component Type"], 0.05)
    grade_multiplier = COMPONENT_GRADE_MULTIPLIERS.get(row["Component Grade"], 1.0)
    
    adjusted_failure_rate = base_failure_rate * grade_multiplier
    reliability = np.exp(-adjusted_failure_rate * mission_duration * 365 * 24)
    return adjusted_failure_rate, reliability

# ✅ Generate Full Report (All Graphs Now Saved)
def generate_report(df, mission_duration):
    output_filename = f"FIDES_Analysis_Report_{mission_duration}Y.xlsx"
    with pd.ExcelWriter(output_filename) as writer:
        df.to_excel(writer, sheet_name="Component Analysis", index=False)

        summary_data = {
            "Total Components": [len(df)],
            "Mission Duration (Years)": [mission_duration],
            "Average Failure Rate": [df["Final Failure Rate"].mean()],
            "Overall System Reliability": [df["Reliability"].prod()],
        }
        summary_df = pd.DataFrame(summary_data)
        summary_df.to_excel(writer, sheet_name="Summary", index=False)

    print(f"✅ Report saved as {output_filename}")

    # Generate and save all plots
    plot_reliability(df, filename="reliability_distribution.png")
    plot_failure_rate_distribution(df, filename="failure_rate_distribution.png")
    plot_monte_carlo_simulation(df, filename="monte_carlo_distribution.png")
    plot_weibull_distribution(df, filename="weibull_distribution.png")

# ✅ GUI Mode (Retained)
def run_fides_gui():
    root = tk.Tk()
    root.title("FIDES Reliability Analysis - v2.8")

    tk.Label(root, text="Enter Mission Duration (Years):").pack()
    mission_duration_var = tk.Entry(root)
    mission_duration_var.pack()

    def process_bom_gui():
        bom_file = filedialog.askopenfilename(filetypes=[("Excel/CSV Files", "*.xlsx;*.csv")])
        if not bom_file:
            messagebox.showerror("Error", "No file selected!")
            return

        mission_duration = int(mission_duration_var.get())
        df = load_bom(bom_file)
        df["Final Failure Rate"], df["Reliability"] = zip(*df.apply(
            lambda row: calculate_failure_rates(row, mission_duration), axis=1
        ))

        generate_report(df, mission_duration)
        messagebox.showinfo("Success", "Analysis complete! Report saved.")

    tk.Button(root, text="Select BOM File", command=process_bom_gui).pack()
    root.mainloop()

if __name__ == "__main__":
    run_fides_gui()
