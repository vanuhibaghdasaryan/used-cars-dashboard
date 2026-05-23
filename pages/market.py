import dash
from dash import dcc, html
import dash_bootstrap_components as dbc
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from data_loader import df

dash.register_page(__name__, path="/market", title="Market Analysis", name="Market Analysis")

def layout():

    # Fuel type chart
    fuel_order = ["Electric", "Hybrid", "Gasoline", "Diesel", "Gasoline + LPG", "Gasoline + CNG"]
    fuel_df = (
        df[df["Fuel_type"].isin(fuel_order)]
        .groupby("Fuel_type")
        .agg(median_price=("Price_PLN", "median"), count=("Price_PLN", "count"))
        .reindex(fuel_order)
        .reset_index()
    )

    colors = [
        "#2ecc71" if f in ["Electric", "Hybrid"]
        else "#3498db" if f == "Diesel"
        else "#e67e22" if "LPG" in f or "CNG" in f
        else "#e74c3c"
        for f in fuel_df["Fuel_type"]
    ]

    fig_fuel = make_subplots(specs=[[{"secondary_y": True}]])
    fig_fuel.add_trace(
        go.Bar(x=fuel_df["Fuel_type"], y=fuel_df["median_price"],
               marker_color=colors, name="Median Price",
               hovertemplate="<b>%{x}</b><br>%{y:,.0f} PLN<extra></extra>"),
        secondary_y=False,
    )
    fig_fuel.add_trace(
        go.Scatter(x=fuel_df["Fuel_type"], y=fuel_df["count"],
                   mode="lines+markers", name="Listings",
                   line=dict(color="#2c3e50", width=2),
                   hovertemplate="<b>%{x}</b><br>%{y:,}<extra></extra>"),
        secondary_y=True,
    )
    fig_fuel.update_layout(
        title="Median Price & Market Share by Fuel Type",
        plot_bgcolor="white", paper_bgcolor="white", height=450,
    )
    fig_fuel.update_yaxes(title_text="Median Price (PLN)", tickformat=",",
                           gridcolor="#f0f0f0", secondary_y=False)
    fig_fuel.update_yaxes(title_text="Number of Listings", secondary_y=True)

    # Heatmap
    type_trans = (
        df.groupby(["Type", "Transmission"])["Price_PLN"]
        .median()
        .unstack("Transmission")
        .reindex(["SUV", "coupe", "sedan", "convertible",
                  "station_wagon", "compact", "minivan", "city_cars", "small_cars"])
        .dropna(how="all")
    )

    fig_heat = go.Figure(data=go.Heatmap(
        z=type_trans.values,
        x=type_trans.columns.tolist(),
        y=type_trans.index.tolist(),
        colorscale="RdYlGn",
        text=[[f"{v:,.0f}" if not np.isnan(v) else "" for v in row]
              for row in type_trans.values],
        texttemplate="%{text}", textfont=dict(size=12),
        hovertemplate="<b>%{y}</b> | <b>%{x}</b><br>%{z:,.0f} PLN<extra></extra>",
        colorbar=dict(title="PLN"),
    ))
    fig_heat.update_layout(
        title="Median Price (PLN) — Body Type × Transmission",
        plot_bgcolor="white", paper_bgcolor="white", height=420,
    )

    # Violin plot
    mileage_df = df[
        (df["Mileage_km"] > 0) & (df["Mileage_km"] < 500_000) &
        (df["Condition"] == "Used") &
        (df["Fuel_type"].isin(["Gasoline", "Diesel", "Hybrid", "Electric", "Gasoline + LPG"]))
    ].copy()

    fig_violin = px.violin(
        mileage_df, x="Fuel_type", y="Mileage_km", color="Fuel_type",
        box=True, points=False,
        color_discrete_map={
            "Gasoline": "#e74c3c", "Diesel": "#3498db",
            "Hybrid": "#2ecc71", "Electric": "#9b59b6", "Gasoline + LPG": "#e67e22",
        },
        labels={"Mileage_km": "Mileage (km)", "Fuel_type": "Fuel Type"},
        title="Mileage Distribution by Fuel Type (Used Cars Only)",
    )
    fig_violin.update_layout(
        plot_bgcolor="white", paper_bgcolor="white",
        height=450, showlegend=False,
        yaxis=dict(tickformat=",", gridcolor="#f0f0f0"),
    )

    # Layout
    return dbc.Container([

        html.H1("Market Analysis", className="fw-bold mb-4"),

        dbc.Row([
            dbc.Col(dbc.Card([
                dbc.CardHeader("Fuel Type — Price & Volume", className="fw-semibold"),
                dbc.CardBody(dcc.Graph(figure=fig_fuel, config={"displayModeBar": False})),
            ], className="shadow-sm border-0"), width=6),

            dbc.Col(dbc.Card([
                dbc.CardHeader("Body Type × Transmission Heatmap", className="fw-semibold"),
                dbc.CardBody(dcc.Graph(figure=fig_heat, config={"displayModeBar": False})),
            ], className="shadow-sm border-0"), width=6),
        ], className="mb-4 g-3"),

        dbc.Row([
            dbc.Col(dbc.Card([
                dbc.CardHeader("Mileage Distribution by Fuel Type", className="fw-semibold"),
                dbc.CardBody(dcc.Graph(figure=fig_violin, config={"displayModeBar": False})),
            ], className="shadow-sm border-0"), width=12),
        ], className="g-3"),

    ], fluid=True)


