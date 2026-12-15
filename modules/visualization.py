import os
import matplotlib.pyplot as plt

def save_dashboard(results):
    os.makedirs("outputs", exist_ok=True)

    fig = plt.figure(figsize=(10, 7))

    plt.plot(results["years"], results["carbon_index"], label="Carbon")
    plt.plot(results["years"], results["water_stress"], label="Water Stress")
    plt.plot(results["years"], results["energy_pressure"], label="Energy Pressure")
    plt.plot(results["years"], results["planet_score"], label="Planet Score")

    plt.xlabel("Year")
    plt.ylabel("Index / Score")
    plt.title("Earth 2050: Ripple Effect")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()

    fig.savefig("outputs/earth2050_dashboard.png", dpi=150)
    plt.close(fig)
