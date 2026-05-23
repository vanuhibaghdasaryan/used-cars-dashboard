import dash
from dash import callback, dcc, html, Input, Output, State
import dash_bootstrap_components as dbc
import plotly.express as px

from data_loader import df

dash.register_page(__name__, path="/explorer", title="Price Explorer", name="Price Explorer")

def layout():

    brand_options = [{"label": b, "value": b}
                     for b in sorted(df["Vehicle_brand"].dropna().unique())]
    fuel_options  = [{"label": f, "value": f}
                     for f in sorted(df["Fuel_type"].dropna().unique())]

    return dbc.Container([

        html.H1("Interactive Price Explorer", className="fw-bold mb-4"),

        dbc.Row([

            # Filter sidebar
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader("Filters", className="fw-semibold"),
                    dbc.CardBody([

                        html.Label("Vehicle Brand", className="fw-semibold small"),
                        dcc.Dropdown(
                            id="brand-dropdown",
                            options=brand_options,
                            multi=True,
                            placeholder="All brands",
                            className="mb-3",
                        ),

                        html.Label("Fuel Type", className="fw-semibold small"),
                        dcc.Dropdown(
                            id="fuel-dropdown",
                            options=fuel_options,
                            multi=True,
                            placeholder="All fuel types",
                            className="mb-3",
                        ),

                        html.Label("Production Year Range", className="fw-semibold small"),
                        dcc.RangeSlider(
                            id="year-slider",
                            min=int(df["Production_year"].min()),
                            max=int(df["Production_year"].max()),
                            value=[2010, 2021],
                            marks={y: str(y) for y in range(
                                int(df["Production_year"].min()),
                                int(df["Production_year"].max()) + 1,
                                5,
                            )},
                            tooltip={"placement": "bottom", "always_visible": True},
                            className="mb-4",
                        ),

                        # mileage as Slider
                        html.Label("Maximum Mileage (km)", className="fw-semibold small"),
                        dcc.Slider(
                            id="mileage-slider",
                            min=0,
                            max=400_000,
                            step=10_000,
                            value=200_000,
                            marks={i: f"{i // 1000}k" for i in range(0, 400_001, 100_000)},
                            tooltip={"placement": "bottom", "always_visible": True},
                            className="mb-4",
                        ),

                        # typed input for max price
                        html.Label("Maximum Price (PLN)", className="fw-semibold small"),
                        dbc.Input(
                            id="price-input",
                            type="number",
                            value=300_000,
                            min=0,
                            step=5_000,
                            className="mb-4",
                        ),

                        # explicit Apply button
                        dbc.Button(
                            [html.I(className="fa fa-search me-2"), "Apply Filters"],
                            id="apply-btn",
                            color="primary",
                            className="w-100",
                            n_clicks=0,
                        ),

                    ]),
                ], className="shadow-sm border-0"),
            ], width=3),

            # Chart area
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader("Price vs Engine Power — colored by Fuel Type",
                                   className="fw-semibold"),
                    dbc.CardBody(dcc.Graph(id="scatter-plot",
                                           config={"displayModeBar": False})),
                ], className="shadow-sm border-0 mb-3"),

                dbc.Card([
                    dbc.CardHeader("Price Distribution of Filtered Cars",
                                   className="fw-semibold"),
                    dbc.CardBody(dcc.Graph(id="hist-plot",
                                           config={"displayModeBar": False})),
                ], className="shadow-sm border-0"),

                html.Div(id="result-count", className="text-muted small mt-2 ms-1"),

            ], width=9),

        ], className="g-3"),

    ], fluid=True)




@callback(
    Output("scatter-plot",  "figure"),
    Output("hist-plot",     "figure"),
    Output("result-count",  "children"),
    Input("apply-btn",      "n_clicks"),   # Button is the primary trigger
    State("brand-dropdown", "value"),
    State("fuel-dropdown",  "value"),
    State("year-slider",    "value"),
    State("mileage-slider", "value"),
    State("price-input",    "value"),
    prevent_initial_call=False,
)
def update_charts(n_clicks, brands, fuels, years, max_mileage, max_price):

    filtered = df.copy()

    if brands:
        filtered = filtered[filtered["Vehicle_brand"].isin(brands)]
    if fuels:
        filtered = filtered[filtered["Fuel_type"].isin(fuels)]

    filtered = filtered[
        (filtered["Production_year"] >= years[0]) &
        (filtered["Production_year"] <= years[1]) &
        (filtered["Mileage_km"]      <= (max_mileage or 400_000)) &
        (filtered["Price_PLN"]       <= (max_price   or 2_000_000))
    ]

    # Sample for scatter performance
    sample = (filtered.sample(3_000, random_state=42)
              if len(filtered) > 3_000 else filtered)

    FUEL_COLORS = {
        "Gasoline": "#e74c3c", "Diesel": "#3498db", "Hybrid": "#2ecc71",
        "Electric": "#9b59b6", "Gasoline + LPG": "#e67e22", "Gasoline + CNG": "#f39c12",
    }

    # Scatter
    scatter_fig = px.scatter(
        sample,
        x="Power_HP", y="Price_PLN", color="Fuel_type",
        color_discrete_map=FUEL_COLORS,
        opacity=0.45,
        labels={"Power_HP": "Engine Power (HP)", "Price_PLN": "Price (PLN)",
                "Fuel_type": "Fuel Type"},
        hover_data={"Production_year": True, "Vehicle_brand": True},
    )
    scatter_fig.update_layout(
        plot_bgcolor="white", paper_bgcolor="white", height=420,
        yaxis=dict(tickformat=",", gridcolor="#f0f0f0"),
        xaxis=dict(gridcolor="#f0f0f0"),
    )

    # Histogram
    hist_fig = px.histogram(
        filtered, x="Price_PLN", nbins=60,
        color_discrete_sequence=["#3498db"],
        labels={"Price_PLN": "Price (PLN)"},
    )
    hist_fig.update_layout(
        plot_bgcolor="white", paper_bgcolor="white", height=320,
        xaxis=dict(tickformat=",", gridcolor="#f0f0f0"),
        yaxis=dict(gridcolor="#f0f0f0"),
    )

    count_msg = (f"Showing {len(filtered):,} listings"
                 + (" (scatter sampled to 3,000)" if len(filtered) > 3_000 else ""))

    return scatter_fig, hist_fig, count_msg


