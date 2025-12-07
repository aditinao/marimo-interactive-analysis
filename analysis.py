# Interactive analysis notebook for Marimo
# Contact: 23f2003906@ds.study.iitm.ac.in

import marimo

__generated_with__ = "0.18.0"  # version hint; doesn't have to be exact
app = marimo.App(width="medium")


@app.cell
def _():
    """
    Cell 1: Imports and global setup.

    - Provides `mo` (Marimo) and `np` (NumPy) to downstream cells.
    - Downstream cells depend on these imports for UI and data generation.
    """
    import marimo as mo
    import numpy as np
    return mo, np


@app.cell
def _(mo):
    """
    Cell 2: Define interactive slider widget.

    - `noise_slider` controls the noise level in the synthetic data.
    - Any cell that *reads* `noise_slider.value` will re-run when the slider moves.
    """
    noise_slider = mo.ui.slider(
        start=0,
        stop=10,
        value=3,
        step=1,
        label="Noise level (σ) for y = 2x + 5 + ε",
        show_value=True,
    )

    # Display the widget in the notebook
    noise_slider

    return (noise_slider,)


@app.cell
def _(np, noise_slider):
    """
    Cell 3: Data generation that depends on the slider.

    Data flow:
    - Reads `noise_slider.value` from Cell 2.
    - Generates synthetic x values.
    - Adds Gaussian noise with std = noise_slider.value.
    - Outputs x, y, and noise for downstream visualization or analysis.
    """
    rng = np.random.default_rng(42)

    # Independent variable
    x = np.linspace(0, 10, 50)

    # Noise term ε ~ N(0, σ^2) where σ = noise_slider.value
    noise = rng.normal(scale=noise_slider.value, size=x.shape)

    # Linear relationship with noise: y = 2x + 5 + ε
    y = 2 * x + 5 + noise

    return x, y, noise


@app.cell
def _(mo, noise_slider, x, y):
    """
    Cell 4: Dynamic Markdown summary.

    Data flow:
    - Depends on:
      - `noise_slider` (from Cell 2)
      - `x`, `y` (from Cell 3)
    - Whenever the slider changes, Cell 3 and Cell 4 re-run.
    - Produces self-documenting Markdown explaining the current state.
    """

    mo.md(
        f"""
# Interactive Linear Relationship

We simulate a simple linear model:

$$
y = 2x + 5 + \\varepsilon,
$$

where \\( \\varepsilon \\sim \\mathcal{{N}}(0, \\sigma^2) \\) and
**σ is controlled by the slider above**.

---

- Current noise level (σ): **{noise_slider.value:.1f}**
- Number of samples: **{len(x)}**

As σ increases, the points \\( (x, y) \\) scatter further away from the line
\\( y = 2x + 5 \\), making the relationship harder to visually detect.

Try moving the slider to compare:

- **Low σ (0–2):** tight points, clear linear trend  
- **Medium σ (3–6):** trend still visible, but noisier  
- **High σ (7–10):** trend becomes harder to distinguish  

This notebook is reactive: changing the slider updates all dependent cells.
        """
    )


if __name__ == "__main__":
    # Run the Marimo app when executed as a script
    app.run()
