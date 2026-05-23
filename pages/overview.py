import dash
from dash import dcc, html
import dash_bootstrap_components as dbc
import plotly.graph_objects as go
from plotly.subplots import make_subplots

from data_loader import df

dash.register_page(__name__, path="/", title="Overview", name="Overview")

def layout():

    median_price   = int(df["Price_PLN"].median())
    median_mileage = int(df["Mileage_km"].median())
    median_hp      = int(df["Power_HP"].median())
    total_listings = len(df)

    # Brand chart
    top_brands  = df["Vehicle_brand"].value_counts().head(15).index.tolist()
    brand_stats = (
        df[df["Vehicle_brand"].isin(top_brands)]
        .groupby("Vehicle_brand")["Price_PLN"]
        .agg(
            median="median",
            q25=lambda x: x.quantile(0.25),
            q75=lambda x: x.quantile(0.75),
        )
        .sort_values("median", ascending=True)
        .reset_index()
    )

    fig_brand = go.Figure()
    fig_brand.add_trace(go.Bar(
        x=brand_stats["median"],
        y=brand_stats["Vehicle_brand"],
        orientation="h",
        marker=dict(
            color=brand_stats["median"],
            colorscale="RdYlGn",
            showscale=False,
        ),
        error_x=dict(
            type="data", symmetric=False,
            array=brand_stats["q75"] - brand_stats["median"],
            arrayminus=brand_stats["median"] - brand_stats["q25"],
            color="rgba(0,0,0,0.3)",
        ),
        hovertemplate="<b>%{y}</b><br>Median: %{x:,.0f} PLN<extra></extra>",
    ))
    fig_brand.add_vline(
        x=df["Price_PLN"].median(),
        line_dash="dash", line_color="#888",
        annotation_text=f"Overall median: {df['Price_PLN'].median():,.0f} PLN",
        annotation_position="top right",
    )
    fig_brand.update_layout(
        title="Median Car Price by Brand (Top 15)",
        xaxis_title="Median Price (PLN)",
        yaxis_title="",
        height=500,
        plot_bgcolor="white",
        paper_bgcolor="white",
        xaxis=dict(gridcolor="#f0f0f0"),
    )

    # Year chart
    year_stats = (
        df.groupby("Production_year")
        .agg(median_price=("Price_PLN", "median"), count=("Price_PLN", "count"))
        .reset_index()
    )
    year_stats = year_stats[year_stats["count"] >= 100].sort_values("Production_year")

    fig_year = make_subplots(specs=[[{"secondary_y": True}]])
    fig_year.add_trace(
        go.Scatter(
            x=year_stats["Production_year"], y=year_stats["median_price"],
            name="Median Price (PLN)", mode="lines+markers",
            line=dict(width=3, color="#3498db"),
            hovertemplate="Year: %{x}<br>%{y:,.0f} PLN<extra></extra>",
        ),
        secondary_y=False,
    )
    fig_year.add_trace(
        go.Bar(
            x=year_stats["Production_year"], y=year_stats["count"],
            name="Listings", opacity=0.3, marker_color="#95a5a6",
            hovertemplate="Year: %{x}<br>%{y:,}<extra></extra>",
        ),
        secondary_y=True,
    )
    fig_year.update_layout(
        title="Median Car Price and Listing Volume by Production Year",
        plot_bgcolor="white", paper_bgcolor="white", height=500,
    )
    fig_year.update_yaxes(title_text="Median Price (PLN)", gridcolor="#f0f0f0", secondary_y=False)
    fig_year.update_yaxes(title_text="Number of Listings", secondary_y=True)

    # Layout
    return dbc.Container([

        html.H1("Used Car Market — Overview", className="fw-bold mb-4"),

        # KPI cards
        dbc.Row([
            dbc.Col(dbc.Card([
                dbc.CardBody([
                    html.Div([
                        html.Div([
                            html.P("Total Listings", className="text-muted mb-1 small"),
                            html.H3(f"{total_listings:,}", className="mb-0 fw-bold"),
                        ]),
                        html.I(className="fa fa-list fa-2x text-primary opacity-75"),
                    ], className="d-flex justify-content-between align-items-center"),
                ])
            ], className="shadow-sm border-0"), width=3),

            dbc.Col(dbc.Card([
                dbc.CardBody([
                    html.Div([
                        html.Div([
                            html.P("Median Price", className="text-muted mb-1 small"),
                            html.H3(f"{median_price:,.0f} PLN", className="mb-0 fw-bold"),
                        ]),
                        html.I(className="fa fa-tag fa-2x text-success opacity-75"),
                    ], className="d-flex justify-content-between align-items-center"),
                ])
            ], className="shadow-sm border-0"), width=3),

            dbc.Col(dbc.Card([
                dbc.CardBody([
                    html.Div([
                        html.Div([
                            html.P("Median Mileage", className="text-muted mb-1 small"),
                            html.H3(f"{median_mileage:,.0f} km", className="mb-0 fw-bold"),
                        ]),
                        html.I(className="fa fa-road fa-2x text-warning opacity-75"),
                    ], className="d-flex justify-content-between align-items-center"),
                ])
            ], className="shadow-sm border-0"), width=3),

            dbc.Col(dbc.Card([
                dbc.CardBody([
                    html.Div([
                        html.Div([
                            html.P("Median Engine Power", className="text-muted mb-1 small"),
                            html.H3(f"{median_hp} HP", className="mb-0 fw-bold"),
                        ]),
                        html.I(className="fa fa-bolt fa-2x text-danger opacity-75"),
                    ], className="d-flex justify-content-between align-items-center"),
                ])
            ], className="shadow-sm border-0"), width=3),

        ], className="mb-4 g-3"),

        # Charts
        dbc.Row([
            dbc.Col(dbc.Card([
                dbc.CardHeader("Brand Comparison", className="fw-semibold"),
                dbc.CardBody(dcc.Graph(figure=fig_brand, config={"displayModeBar": False})),
            ], className="shadow-sm border-0"), width=6),

            dbc.Col(dbc.Card([
                dbc.CardHeader("Price Trend by Production Year", className="fw-semibold"),
                dbc.CardBody(dcc.Graph(figure=fig_year, config={"displayModeBar": False})),
            ], className="shadow-sm border-0"), width=6),
        ], className="g-3"),

    ], fluid=True)


