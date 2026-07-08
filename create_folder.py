import os

# Your base directory
base_path = r"C:\Users\adity\Downloads\Hardware-Aware-ANN2SNN-FPGA-Accelerator"

# List of all the subdirectories we need
folders = [
    "configs",
    "core",
    "utils",
    "datasets",
    "models/ann",
    "models/snn",
    "models/common",
    "training",
    "conversion",
    "hardware/optimization",
    "hardware/estimator",
    "hardware/scheduler",
    "quantization",
    "export",
    "evaluation",
    "deployment",
    "rtl",
    "docs",
    "scripts",
    "tests",
    "outputs/checkpoints",
    "outputs/logs",
    "outputs/plots",
    "outputs/csv",
    "outputs/tensorboard",
    "outputs/activations",
    "outputs/thresholds",
    "outputs/fpga",
    "outputs/exported_models"
]

# Loop through and create them
for folder in folders:
    # Combine base path with the folder name
    path = os.path.join(base_path, folder)
    # exist_ok=True prevents errors if the folder already exists
    os.makedirs(path, exist_ok=True)
    print(f"Created: {path}")

print("\nSuccess! All folders have been created.")