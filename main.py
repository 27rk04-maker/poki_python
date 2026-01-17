import subprocess
import os

def run_script(script_name):
    print(f"\n" + "="*40)
    print(f"RUNNING: {script_name}")
    print("="*40)
    result = subprocess.run(['python', script_name], capture_output=True, text=True)
    if result.returncode == 0:
        print(result.stdout)
    else:
        print(f"Error running {script_name}:")
        print(result.stderr)

if __name__ == "__main__":
    print("🚀 Starting Pokémon Data Science Project...")
    
    # Run EDA
    run_script('pokemon_eda.py')
    
    # Run ML
    run_script('pokemon_ml.py')
    
    print("\n" + "="*40)
    print("✅ ANALYSIS COMPLETE")
    print("All plots can be found in the 'plots/' directory.")
    print("Model saved as 'legendary_predictor.joblib'.")
    print("="*40)
