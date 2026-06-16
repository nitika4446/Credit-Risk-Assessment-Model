import plotly.express as px

def risk_distribution(df):

    fig = px.pie(
        df,
        names="Risk_Category",
        title="Risk Distribution"
    )

    return fig