# analysis.py

# Data Scientist Email: 22f3002903@ds.study.iitm.ac.in

import marimo as mo
import pandas as pd
import numpy as np

# Cell 1: Data Initialization
# This cell initializes our dataset.
# Subsequent cells will depend on `data_df`.
data = {
    "X": np.linspace(0, 10, 100),
    "Y": np.random.normal(5, 2, 100),
    "Z": np.random.normal(10, 3, 100)
}
data_df = pd.DataFrame(data)

mo.md(f"### Dataset Preview")
data_df # Marimo automatically displays dataframes

# Cell 2: Interactive Slider for Threshold
# This cell defines an interactive slider widget.
# The 'threshold_slider' value will be used in Cell 3.
# Data flow: No explicit dependency from previous cells, but 'threshold_slider'
# impacts Cell 3's output.
threshold_slider = mo.ui.slider(
    value=5,
    start=0,
    stop=10,
    step=0.1,
    label="Select Threshold for Y"
)
mo.md(f"**Current Threshold:** {threshold_slider}")

# Cell 3: Data Filtering and Aggregation
# This cell depends on `data_df` (from Cell 1) and `threshold_slider` (from Cell 2).
# It filters the data based on the slider's value and calculates a mean.
# Data flow: `data_df` (Cell 1) -> `filtered_data_df`, `threshold_slider` (Cell 2) -> `filtered_data_df`
filtered_data_df = data_df[data_df["Y"] > threshold_slider.value]
mean_z_above_threshold = filtered_data_df["Z"].mean()

# Cell 4: Dynamic Markdown Output
# This cell dynamically updates its output based on `threshold_slider` and `mean_z_above_threshold`.
# It directly depends on `threshold_slider` (Cell 2) and `mean_z_above_threshold` (Cell 3).
# Data flow: `threshold_slider` (Cell 2) -> Markdown output, `mean_z_above_threshold` (Cell 3) -> Markdown output
if not filtered_data_df.empty:
    mo.md(
        f"""
        ---
        ## Analysis Results

        When the Y-value threshold is set to **{threshold_slider.value:.2f}**,
        we have **{len(filtered_data_df)}** data points where Y is above this threshold.

        For these filtered data points, the **average Z-value is: {mean_z_above_threshold:.2f}**.
        """
    )
else:
    mo.md(
        f"""
        ---
        ## Analysis Results

        No data points found where Y is above the threshold of **{threshold_slider.value:.2f}**.
        """
    )