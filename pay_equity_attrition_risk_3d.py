import pandas as pd
import numpy as np
import plotly.express as px

np.random.seed(42)

n = 100

departamentos = np.array(["Data", "Engineering", "Finance", "HR", "Operations", "Sales", "Marketing", "Legal"])
roles = np.array(["Analyst", "Specialist", "Senior Specialist", "Manager", "Senior Manager", "Director", "VP"])

df = pd.DataFrame({
    "Empleado": [f"EMP-{str(i).zfill(3)}" for i in range(1, n + 1)],
    "Departamento": np.random.choice(departamentos, n, p=[0.12, 0.18, 0.14, 0.10, 0.16, 0.14, 0.10, 0.06]),
    "Antigüedad": np.random.randint(1, 21, n),
    "Jerarquía": np.random.choice(np.arange(1, 11), n, p=[0.08, 0.10, 0.12, 0.14, 0.15, 0.14, 0.11, 0.08, 0.05, 0.03])
})

df["Rol"] = pd.cut(
    df["Jerarquía"],
    bins=[0, 2, 4, 6, 7, 8, 9, 10],
    labels=roles,
    include_lowest=True
).astype(str)

ajuste_departamento = {
    "Data": 9000,
    "Engineering": 12000,
    "Finance": 7000,
    "HR": -2000,
    "Operations": 1000,
    "Sales": 6000,
    "Marketing": 3000,
    "Legal": 10000
}

df["Ajuste departamento"] = df["Departamento"].map(ajuste_departamento)

salario_base_estimado = (
    36000
    + df["Antigüedad"] * 1900
    + df["Jerarquía"] * 8200
    + df["Antigüedad"] * df["Jerarquía"] * 180
    + df["Ajuste departamento"]
)

df["Salario anual"] = salario_base_estimado + np.random.normal(0, 8500, n)

candidatos_riesgo = df[(df["Antigüedad"] >= 10) & (df["Jerarquía"] >= 7)].sample(
    min(10, len(df[(df["Antigüedad"] >= 10) & (df["Jerarquía"] >= 7)])),
    random_state=42
).index

df.loc[candidatos_riesgo, "Salario anual"] *= np.random.uniform(0.58, 0.76, len(candidatos_riesgo))

outliers_altos = df.sample(3, random_state=7).index
df.loc[outliers_altos, "Salario anual"] *= np.random.uniform(1.35, 1.55, len(outliers_altos))

df["Salario anual"] = df["Salario anual"].clip(lower=32000).round(0)

df["Brecha salarial %"] = ((salario_base_estimado - df["Salario anual"]) / salario_base_estimado * 100).round(1)

df["Riesgo de fuga"] = (
    0.40 * (df["Antigüedad"] / 20)
    + 0.35 * (df["Jerarquía"] / 10)
    + 0.25 * np.maximum(df["Brecha salarial %"], 0) / 45
).clip(0, 1).round(3)

q1 = df["Salario anual"].quantile(0.25)
q3 = df["Salario anual"].quantile(0.75)
iqr = q3 - q1

df["Outlier"] = np.where(
    (df["Salario anual"] < q1 - 1.5 * iqr) | (df["Salario anual"] > q3 + 1.5 * iqr),
    "Outlier",
    "Normal"
)

fig = px.scatter_3d(
    df,
    x="Antigüedad",
    y="Jerarquía",
    z="Salario anual",
    color="Riesgo de fuga",
    symbol="Outlier",
    size=np.where(df["Outlier"] == "Outlier", 10, 6),
    color_continuous_scale="Turbo",
    hover_name="Empleado",
    hover_data={
        "Departamento": True,
        "Rol": True,
        "Antigüedad": True,
        "Jerarquía": True,
        "Salario anual": ":,.0f",
        "Brecha salarial %": True,
        "Riesgo de fuga": True,
        "Outlier": True
    },
    title="3D Scatter Plot: Pay Equity and Talent Attrition Risk",
    labels={
        "Antigüedad": "Antigüedad en la empresa (años)",
        "Jerarquía": "Jerarquía / complejidad del puesto",
        "Salario anual": "Salario anual (USD)",
        "Riesgo de fuga": "Riesgo de fuga"
    }
)

fig.update_traces(marker=dict(opacity=0.82, line=dict(width=0.7, color="black")))

fig.update_layout(
    scene=dict(
        xaxis=dict(title="Antigüedad (1-20 años)", range=[0, 21]),
        yaxis=dict(title="Jerarquía (1-10)", range=[0, 11]),
        zaxis=dict(title="Salario anual (USD)")
    ),
    coloraxis_colorbar=dict(title="Riesgo de fuga"),
    legend_title_text="Identificación"
)

fig.show()
