import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("Penguins Data.csv")

def pltF_hist(column, bins, color, title, xlabel, ylabel, grid=True, linestyle='--'):
    plt.hist(df[column].dropna(), bins=bins, color=color, edgecolor='black', alpha=0.8)
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid(grid, linestyle=linestyle)
    plt.show()

pltF_hist("Flipper Length (mm)", 20, "skyblue", "Distribution of Flipper Length (mm)", "Flipper Length (mm)", "Frequency")
pltF_hist("Culmen Length (mm)", 15, "salmon", "Culmen Length Distribution", "Culmen Length (mm)", "Count", grid=False)
pltF_hist("Culmen Depth (mm)", 25, "lightgreen", "Culmen Depth Variation", "Culmen Depth (mm)", "Frequency", linestyle=':')
pltF_hist("Body Mass (g)", 30, "plum", "Body Mass Distribution", "Body Mass (g)", "Number of Penguins")
pltF_hist("Delta 15 N (o/oo)", 18, "gold", "Nitrogen Isotope Ratio (15N)", "δ15N (o/oo)", "Frequency")
pltF_hist("Delta 13 C (o/oo)", 18, "teal", "Carbon Isotope Ratio (13C)", "13C (o/oo)", "Count", linestyle=':')