import marimo

app = marimo.App()

@app.cell
def first_cell():
    import pandas as pd
    import numpy as np
    print("Marimo Notebook Loaded Successfully")
    return pd, np

