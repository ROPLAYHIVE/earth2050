from modules.input_handler import get_user_profile
from modules.footprint import calculate_footprint
from simulation import simulate_2050
from modules.visualization import save_dashboard

def main():
    print("=" * 60)
    print("EARTH 2050: THE RIPPLE EFFECT")
    print("Individual Decisions, Global Consequences")
    print("=" * 60)

    profile = get_user_profile()
    footprint = calculate_footprint(profile)

    print("\n--- YOUR INDIVIDUAL IMPACT ---")
    for key, value in footprint.items():
        print(f"{key.replace('_', ' ').title()}: {value:.2f}")

    print("\nRunning ripple-effect simulation to 2050...")
    results = simulate_2050(profile, footprint)

    print("\n--- 2050 SCENARIO ---")
    print(f"Carbon index      : {results['carbon_index'][-1]:.2f}")
    print(f"Water stress      : {results['water_stress'][-1]:.2f}")
    print(f"Energy pressure   : {results['energy_pressure'][-1]:.2f}")
    print(f"Planet score      : {results['planet_score'][-1]:.2f}")
    print(f"Classification    : {results['classification']}")

    save_dashboard(results)
    print("\nDashboard saved in outputs/earth2050_dashboard.png")
    print("Try changing your choices and run the simulation again.")
    
if __name__ == "__main__":
    main()