import pandas as pd
import matplotlib.pyplot as plt

# Comparison data
data = {
    "Model": ["VAE", "GAN", "Diffusion"],
    "Realism": [65, 85, 95],
    "Sharpness": [60, 88, 97],
    "Training Stability": [90, 70, 80]
}

df = pd.DataFrame(data)

print("\nModel Comparison Table\n")
print(df)

# Plot graph
plt.figure(figsize=(7, 4))

plt.plot(df["Model"], df["Realism"], marker="o", label="Realism")
plt.plot(df["Model"], df["Sharpness"], marker="o", label="Sharpness")
plt.plot(df["Model"], df["Training Stability"], marker="o", label="Stability")

plt.title("Image Generation Model Comparison")
plt.ylabel("Score")
plt.ylim(0, 100)
plt.legend()
plt.grid(True)

plt.show()