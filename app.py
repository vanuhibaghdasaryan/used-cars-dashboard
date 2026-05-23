import dash
from dash import html
import dash_bootstrap_components as dbc

app = dash.Dash(
    __name__,
    use_pages=True,
    pages_folder="pages",
    assets_folder="assets",
    external_stylesheets=[dbc.themes.BOOTSTRAP, dbc.icons.FONT_AWESOME],
    suppress_callback_exceptions=True,
)

server = app.server

navbar = dbc.NavbarSimple(
    brand="Used Cars Dashboard",
    brand_href="/",
    color="primary",
    dark=True,
    children=[
        dbc.NavItem(
            dbc.NavLink(page["name"], href=page["path"], active="exact")
        )
        for page in dash.page_registry.values()
    ],
)

app.layout = dbc.Container(
    [
        navbar,
        html.Br(),
        dash.page_container,
    ],
    fluid=True,
)

if __name__ == "__main__":
    app.run(debug=True)
