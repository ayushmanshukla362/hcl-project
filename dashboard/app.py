"""
Sales Performance Dashboard (Streamlit + Plotly)
Interactive business intelligence dashboard built on data/cleaned_sales.csv.
"""

from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

# ---------------------------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Sales Performance Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Clean dark-mode styling for KPI cards and spacing (1920x1080 friendly)
st.markdown(
    """
    <style>
    .block-container {
        padding-top: 1.25rem;
        padding-bottom: 1.25rem;
        padding-left: 1.75rem;
        padding-right: 1.75rem;
    }
    .kpi-card {
        background-color: #161B22;
        border: 1px solid #30363D;
        border-top: 3px solid #3B82F6;
        border-radius: 8px;
        padding: 14px 16px;
        min-height: 112px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }
    .kpi-label {
        font-size: 0.78rem;
        font-weight: 600;
        color: #8B949E;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-bottom: 6px;
    }
    .kpi-value {
        font-size: 1.70rem;
        font-weight: 700;
        color: #F0F6FC;
        line-height: 1.15;
        white-space: nowrap;
    }
    .kpi-value-product {
        font-size: 0.98rem;
        font-weight: 700;
        color: #F0F6FC;
        line-height: 1.3;
        word-wrap: break-word;
    }
    .kpi-sub {
        font-size: 0.78rem;
        color: #8B949E;
        margin-top: 6px;
        white-space: nowrap;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Consistent professional dark-theme palette
PALETTE = ["#3B82F6", "#14B8A6", "#6366F1", "#0EA5E9"]
GRID_COLOR = "rgba(255, 255, 255, 0.08)"


# ---------------------------------------------------------------------------
# Formatting & Data Helpers
# ---------------------------------------------------------------------------
def format_compact_currency(value: float) -> str:
    """Format currency values compactly (e.g., $2.30M, $725.5K, $458.56)."""
    abs_val = abs(value)
    sign = "-" if value < 0 else ""
    if abs_val >= 1_000_000:
        return f"{sign}${abs_val / 1_000_000:.2f}M"
    if abs_val >= 1_000:
        return f"{sign}${abs_val / 1_000:.1f}K"
    return f"{sign}${abs_val:,.2f}"


def truncate_label(text: str, max_len: int = 44) -> str:
    """Shorten overly long axis labels while keeping them readable."""
    return text if len(text) <= max_len else text[: max_len - 3] + "..."


@st.cache_data
def load_sales_data() -> pd.DataFrame:
    """Load and prepare the cleaned sales dataset."""
    project_root = Path(__file__).resolve().parent.parent
    data_path = project_root / "data" / "cleaned_sales.csv"
    df = pd.read_csv(data_path)
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    df["Ship Date"] = pd.to_datetime(df["Ship Date"])
    return df


def compute_kpis(df: pd.DataFrame) -> dict:
    """Calculate the five core business KPIs dynamically from filtered data."""
    total_sales = float(df["Sales"].sum())
    total_orders = int(df["Order ID"].nunique())
    total_quantity = int(df["Quantity"].sum())
    avg_order_value = total_sales / total_orders if total_orders > 0 else 0.0

    product_sales = df.groupby("Product Name")["Sales"].sum().sort_values(ascending=False)
    if not product_sales.empty:
        best_product = str(product_sales.index[0])
        best_product_sales = float(product_sales.iloc[0])
    else:
        best_product = "N/A"
        best_product_sales = 0.0

    return {
        "total_sales": total_sales,
        "total_orders": total_orders,
        "total_quantity": total_quantity,
        "avg_order_value": avg_order_value,
        "best_product": best_product,
        "best_product_sales": best_product_sales,
    }


def apply_common_layout(fig, title: str, height: int, margin: dict):
    """Apply consistent dark styling and typography across all Plotly charts."""
    fig.update_layout(
        template="plotly_dark",
        title=dict(text=title, font=dict(size=15, color="#F0F6FC"), x=0.01),
        paper_bgcolor="#161B22",
        plot_bgcolor="#161B22",
        font=dict(color="#C9D1D9", size=12),
        height=height,
        margin=margin,
    )
    return fig


def main() -> None:
    df = load_sales_data()

    # -----------------------------------------------------------------------
    # Sidebar Slicers (Clean 'All' default with multi-select capability)
    # -----------------------------------------------------------------------
    st.sidebar.header("Filters")
    st.sidebar.caption("Leave a filter blank to include all values.")

    years = sorted(df["Order Year"].unique().tolist())
    regions = sorted(df["Region"].unique().tolist())
    categories = sorted(df["Category"].unique().tolist())

    selected_years = st.sidebar.multiselect(
        "Order Year", options=years, default=[], placeholder="All Years"
    )
    selected_regions = st.sidebar.multiselect(
        "Region", options=regions, default=[], placeholder="All Regions"
    )
    selected_categories = st.sidebar.multiselect(
        "Product Category", options=categories, default=[], placeholder="All Categories"
    )

    active_years = selected_years if selected_years else years
    active_regions = selected_regions if selected_regions else regions
    active_categories = selected_categories if selected_categories else categories

    filtered_df = df[
        df["Order Year"].isin(active_years)
        & df["Region"].isin(active_regions)
        & df["Category"].isin(active_categories)
    ]

    st.sidebar.markdown("---")
    st.sidebar.caption(
        f"**Active Scope:** {len(filtered_df):,} / {len(df):,} order lines"
    )
    st.sidebar.caption(
        f"**Years:** {', '.join(map(str, active_years)) if selected_years else 'All (2017–2020)'}"
    )
    st.sidebar.caption(
        f"**Regions:** {', '.join(active_regions) if selected_regions else 'All'}"
    )
    st.sidebar.caption(
        f"**Categories:** {', '.join(active_categories) if selected_categories else 'All'}"
    )

    # -----------------------------------------------------------------------
    # Header
    # -----------------------------------------------------------------------
    st.title("Sales Performance Dashboard")
    st.caption(
        "Interactive retail sales analytics powered by Python, Pandas, and Plotly "
        "| Dataset: Sample Superstore (Jan 2017 – Dec 2020)"
    )

    if filtered_df.empty:
        st.warning("No records match the current filter selection.")
        st.stop()

    # -----------------------------------------------------------------------
    # 5 Balanced KPI Cards
    # -----------------------------------------------------------------------
    kpis = compute_kpis(filtered_df)
    c1, c2, c3, c4, c5 = st.columns([1, 1, 1, 1, 1.45])

    with c1:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Total Sales</div>
                <div class="kpi-value">{format_compact_currency(kpis['total_sales'])}</div>
                <div class="kpi-sub">Exact: ${kpis['total_sales']:,.2f}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Total Orders</div>
                <div class="kpi-value">{kpis['total_orders']:,}</div>
                <div class="kpi-sub">Unique Order IDs</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Total Quantity Sold</div>
                <div class="kpi-value">{kpis['total_quantity']:,}</div>
                <div class="kpi-sub">Total units shipped</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c4:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Average Order Value</div>
                <div class="kpi-value">${kpis['avg_order_value']:,.2f}</div>
                <div class="kpi-sub">Sales per unique order</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    with c5:
        st.markdown(
            f"""
            <div class="kpi-card">
                <div class="kpi-label">Best-Selling Product</div>
                <div class="kpi-value-product">{kpis['best_product']}</div>
                <div class="kpi-sub">Revenue: ${kpis['best_product_sales']:,.2f}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("<div style='height: 16px;'></div>", unsafe_allow_html=True)

    # -----------------------------------------------------------------------
    # Row 1: Monthly Sales Trend & Sales by Category (Donut)
    # -----------------------------------------------------------------------
    row1_left, row1_right = st.columns([1.75, 1])

    with row1_left:
        monthly_df = (
            filtered_df.groupby("Year_Month", as_index=False)["Sales"]
            .sum()
            .sort_values("Year_Month")
        )
        monthly_df["Month_Date"] = pd.to_datetime(monthly_df["Year_Month"] + "-01")

        fig_monthly = px.line(
            monthly_df,
            x="Month_Date",
            y="Sales",
            markers=True,
            labels={"Month_Date": "", "Sales": "Total Sales ($)"},
            color_discrete_sequence=["#3B82F6"],
        )
        fig_monthly.update_traces(
            line=dict(width=2.5),
            marker=dict(size=6),
            hovertemplate="<b>%{x|%b %Y}</b><br>Sales: $%{y:,.2f}<extra></extra>",
        )
        fig_monthly.update_xaxes(
            dtick="M4",
            tickformat="%b %Y",
            showgrid=False,
            tickangle=0,
        )
        fig_monthly.update_yaxes(
            tickprefix="$",
            tickformat="~s",
            gridcolor=GRID_COLOR,
            zeroline=False,
        )
        apply_common_layout(
            fig_monthly,
            title="Monthly Sales Trend (Jan 2017 – Dec 2020)",
            height=360,
            margin=dict(t=48, b=36, l=16, r=20),
        )
        st.plotly_chart(fig_monthly, use_container_width=True)

    with row1_right:
        cat_sales_df = (
            filtered_df.groupby("Category", as_index=False)["Sales"]
            .sum()
            .sort_values("Sales", ascending=False)
        )
        fig_cat_donut = px.pie(
            cat_sales_df,
            names="Category",
            values="Sales",
            hole=0.50,
            color_discrete_sequence=PALETTE,
        )
        fig_cat_donut.update_traces(
            textposition="inside",
            textinfo="label+percent",
            textfont=dict(color="#F0F6FC", size=12),
            hovertemplate="<b>%{label}</b><br>Sales: $%{value:,.2f}<br>Share: %{percent}<extra></extra>",
        )
        apply_common_layout(
            fig_cat_donut,
            title="Sales by Product Category",
            height=360,
            margin=dict(t=48, b=36, l=12, r=12),
        )
        fig_cat_donut.update_layout(
            showlegend=True,
            legend=dict(orientation="h", yanchor="bottom", y=-0.12, xanchor="center", x=0.5),
        )
        st.plotly_chart(fig_cat_donut, use_container_width=True)

    # -----------------------------------------------------------------------
    # Row 2: Top 10 Products, Sales by Region, Quantity Sold by Category
    # -----------------------------------------------------------------------
    row2_left, row2_mid, row2_right = st.columns([1.65, 1.0, 0.95])

    with row2_left:
        top10_df = (
            filtered_df.groupby("Product Name", as_index=False)["Sales"]
            .sum()
            .sort_values("Sales", ascending=False)
            .head(10)
            .sort_values("Sales", ascending=True)
        )
        top10_df["Display Name"] = top10_df["Product Name"].apply(
            lambda s: truncate_label(s, 42)
        )
        top10_df["Sales Label"] = top10_df["Sales"].apply(format_compact_currency)

        fig_top10 = px.bar(
            top10_df,
            x="Sales",
            y="Display Name",
            orientation="h",
            text="Sales Label",
            labels={"Sales": "Total Sales ($)", "Display Name": ""},
            custom_data=["Product Name"],
            color_discrete_sequence=["#3B82F6"],
        )
        fig_top10.update_traces(
            textposition="outside",
            cliponaxis=False,
            textfont=dict(color="#C9D1D9", size=11),
            hovertemplate="<b>%{customdata[0]}</b><br>Sales: $%{x:,.2f}<extra></extra>",
        )
        fig_top10.update_xaxes(
            tickprefix="$",
            tickformat="~s",
            range=[0, top10_df["Sales"].max() * 1.24],
            gridcolor=GRID_COLOR,
            zeroline=False,
        )
        fig_top10.update_yaxes(automargin=True, tickfont=dict(size=11))
        apply_common_layout(
            fig_top10,
            title="Top 10 Products by Sales",
            height=400,
            margin=dict(t=48, b=32, l=12, r=36),
        )
        st.plotly_chart(fig_top10, use_container_width=True)

    with row2_mid:
        reg_df = (
            filtered_df.groupby("Region", as_index=False)["Sales"]
            .sum()
            .sort_values("Sales", ascending=True)
        )
        reg_df["Sales Label"] = reg_df["Sales"].apply(format_compact_currency)

        fig_region = px.bar(
            reg_df,
            x="Sales",
            y="Region",
            orientation="h",
            text="Sales Label",
            labels={"Sales": "Total Sales ($)", "Region": ""},
            color_discrete_sequence=["#14B8A6"],
        )
        fig_region.update_traces(
            textposition="inside",
            insidetextanchor="end",
            textfont=dict(color="#FFFFFF", size=12),
            hovertemplate="<b>%{y}</b><br>Sales: $%{x:,.2f}<extra></extra>",
        )
        fig_region.update_xaxes(
            tickprefix="$",
            tickformat="~s",
            range=[0, reg_df["Sales"].max() * 1.12],
            gridcolor=GRID_COLOR,
            zeroline=False,
        )
        fig_region.update_yaxes(automargin=True)
        apply_common_layout(
            fig_region,
            title="Sales by Region",
            height=400,
            margin=dict(t=48, b=32, l=12, r=24),
        )
        st.plotly_chart(fig_region, use_container_width=True)

    with row2_right:
        qty_df = (
            filtered_df.groupby("Category", as_index=False)["Quantity"]
            .sum()
            .sort_values("Quantity", ascending=False)
        )
        fig_qty = px.bar(
            qty_df,
            x="Category",
            y="Quantity",
            labels={"Category": "", "Quantity": "Units Sold"},
            color="Category",
            color_discrete_sequence=PALETTE,
        )
        fig_qty.update_traces(
            texttemplate="%{y:,}",
            textposition="outside",
            cliponaxis=False,
            textfont=dict(color="#C9D1D9", size=11),
            hovertemplate="<b>%{x}</b><br>Quantity Sold: %{y:,}<extra></extra>",
        )
        fig_qty.update_xaxes(tickfont=dict(size=11))
        fig_qty.update_yaxes(
            tickformat=",",
            range=[0, qty_df["Quantity"].max() * 1.18],
            gridcolor=GRID_COLOR,
            zeroline=False,
        )
        apply_common_layout(
            fig_qty,
            title="Quantity Sold by Category",
            height=400,
            margin=dict(t=48, b=32, l=16, r=16),
        )
        fig_qty.update_layout(showlegend=False)
        st.plotly_chart(fig_qty, use_container_width=True)


if __name__ == "__main__":
    main()
