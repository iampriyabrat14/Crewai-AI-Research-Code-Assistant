import matplotlib.pyplot as plt
import uuid
import os

def generate_chart(df):
    if df.shape[1] < 2:
        return None

    x_col = df.columns[0]
    y_col = df.columns[1]

    if not df[y_col].dtype.kind in "iufc":
        return None

    os.makedirs("static/charts", exist_ok=True)
    filename = f"static/charts/{uuid.uuid4()}.png"

    plt.figure(figsize=(8, 4))
    plt.plot(df[x_col], df[y_col])
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(filename)
    plt.close()

    return filename
