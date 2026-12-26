
import streamlit as st
import mysql.connector
import pandas as pd
import plotly.express as px

from config.db_config import DB_CONFIG


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Urban Pulse | NYC 311 Analytics",
    page_icon="🏙️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. GLASSMORPHISM DESIGN
# ==========================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background:
        radial-gradient(ellipse at 10% 10%, rgba(83,75,190,0.35), transparent 35%),
        radial-gradient(ellipse at 90% 20%, rgba(0,183,212,0.22), transparent 35%),
        linear-gradient(135deg,#090D20 0%,#111936 50%,#10142C 100%);
    color: #F1F5FF;
    font-family: 'Inter', sans-serif;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: rgba(16,23,51,0.85);
    border-right: 1px solid rgba(255,255,255,0.10);
}

[data-testid="stSidebar"] * {
    color: #E5EBFF;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

h1,h2,h3 {
    color: #F4F6FF !important;
    font-family: 'Inter', sans-serif !important;
}

p,label,.stCaption {
    color: #AAB7D4;
}

.hero {
    padding: 32px;
    border-radius: 24px;
    background: linear-gradient(
        120deg,
        rgba(85,95,190,0.24),
        rgba(23,185,210,0.10)
    );
    border: 1px solid rgba(255,255,255,0.16);
    backdrop-filter: blur(18px);
    box-shadow: 0 12px 40px rgba(0,0,0,0.18);
    margin-bottom: 28px;
}

.eyebrow {
    color: #63E5E8;
    font-size: 12px;
    letter-spacing: 3px;
    font-weight: 700;
    text-transform: uppercase;
}

.hero-title {
    color: #FFFFFF;
    font-size: 42px;
    font-weight: 800;
    margin: 10px 0;
    letter-spacing: -1.5px;
}

.hero-description {
    color: #B8C5E0;
    font-size: 15px;
    line-height: 1.7;
}

.section-heading {
    font-size: 21px;
    font-weight: 700;
    color: #F4F6FF;
    margin-top: 28px;
    margin-bottom: 5px;
}

.section-subtitle {
    color: #91A2C5;
    font-size: 13px;
    margin-bottom: 18px;
}

.kpi-card {
    background: linear-gradient(
        145deg,
        rgba(255,255,255,0.12),
        rgba(255,255,255,0.035)
    );
    border: 1px solid rgba(255,255,255,0.16);
    border-radius: 18px;
    padding: 21px 18px;
    min-height: 135px;
    backdrop-filter: blur(18px);
    box-shadow: 0 8px 28px rgba(0,0,0,0.15);
    transition: all 0.25s ease;
}

.kpi-card:hover {
    transform: translateY(-4px);
    border-color: rgba(92,220,240,0.55);
    box-shadow: 0 12px 32px rgba(28,180,220,0.12);
}

.kpi-icon {
    font-size: 22px;
    margin-bottom: 12px;
}

.kpi-value {
    font-size: 27px;
    font-weight: 800;
    color: #FFFFFF;
    letter-spacing: -0.8px;
}

.kpi-label {
    color: #AAB9D8;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 1px;
    margin-top: 7px;
    text-transform: uppercase;
}

.glass-panel {
    background: rgba(255,255,255,0.055);
    border: 1px solid rgba(255,255,255,0.12);
    border-radius: 20px;
    padding: 15px 15px 5px 15px;
    backdrop-filter: blur(16px);
    box-shadow: 0 8px 28px rgba(0,0,0,0.12);
}

.summary-card {
    background: linear-gradient(
        120deg,
        rgba(70,110,205,0.24),
        rgba(0,190,210,0.13)
    );
    border: 1px solid rgba(100,220,240,0.25);
    border-radius: 20px;
    padding: 25px;
    margin: 12px 0;
}

.summary-number {
    font-size: 38px;
    font-weight: 800;
    color: #FFFFFF;
}

.summary-label {
    color: #B8C9E8;
    font-size: 13px;
}

.data-note {
    background: rgba(255,255,255,0.045);
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 12px;
    padding: 14px 18px;
    color: #AAB9D8;
    font-size: 12px;
    line-height: 1.7;
    margin-top: 14px;
}

.note-title {
    color: #63E5E8;
    font-weight: 700;
    letter-spacing: 1.5px;
    font-size: 11px;
}

hr {
    border-color: rgba(255,255,255,0.10) !important;
    margin: 25px 0 !important;
}

footer,#MainMenu {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("""
    <div style="padding:12px 0 25px 0;">
        <div style="font-size:28px;">🏙️</div>
        <div style="font-size:22px;font-weight:800;color:white;">
            urban pulse.
        </div>
        <div style="font-size:11px;color:#8FA4CC;letter-spacing:2px;">
            NYC CITY INTELLIGENCE
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### ✦ Dashboard")
    st.markdown("Overview of NYC 311 service requests.")

    st.markdown("---")

    st.markdown("### 📊 ANALYTICS")
    st.markdown("""
    - Complaint Categories
    - Borough Distribution
    - Agency Workload
    - Time-Based Demand
    - Resolution Analysis
    """)

    st.markdown("---")

    st.markdown("### 📅 DATA COVERAGE")
    st.markdown("December 2026")

    st.markdown("---")

    st.caption("Built with Python · MySQL · Streamlit")


# ==========================================
# 4. HERO SECTION
# ==========================================

st.markdown("""
<div class="hero">
    <div class="eyebrow">CITY INTELLIGENCE / 2026</div>
    <div class="hero-title">Understanding the pulse of New York.</div>
    <div class="hero-description">
        Explore public complaints, discover geographical patterns,
        analyse agency workload and understand service resolution
        across New York City.
    </div>
</div>
""", unsafe_allow_html=True)


# ==========================================
# 5. DATABASE CONNECTION
# ==========================================

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)


def fetch_data(query):

    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute(query)
        result = cursor.fetchall()

        return pd.DataFrame(result)

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


# ==========================================
# 6. PLOTLY GLASS THEME
# ==========================================

def style_chart(fig, height=420):

    fig.update_layout(
        template="plotly_dark",
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="Inter, sans-serif",
            color="#DCE6FF",
            size=12
        ),
        title=dict(
            font=dict(size=16, color="#F3F6FF"),
            x=0.03,
            xanchor="left"
        ),
        margin=dict(l=20, r=20, t=65, b=35),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color="#C6D3F0")
        ),
        xaxis=dict(
            showgrid=True,
            gridcolor="rgba(255,255,255,0.07)",
            zerolinecolor="rgba(255,255,255,0.08)"
        ),
        yaxis=dict(
            showgrid=True,
            gridcolor="rgba(255,255,255,0.07)",
            zerolinecolor="rgba(255,255,255,0.08)"
        )
    )

    return fig


# ==========================================
# 7. DASHBOARD DATA
# ==========================================

try:

    # KPI 1: Total requests

    total_data = fetch_data("""
        SELECT COUNT(DISTINCT unique_key) AS total_requests
        FROM complaints
    """)

    total_requests = total_data.iloc[0]["total_requests"]


    # KPI 2: Recorded closure percentage

    closure_data = fetch_data("""
        SELECT
            ROUND(
                SUM(CASE WHEN status = 'Closed' THEN 1 ELSE 0 END)
                * 100.0 / COUNT(*),
                2
            ) AS closure_percentage
        FROM complaints
    """)

    closure_percentage = closure_data.iloc[0]["closure_percentage"]


    # KPI 3: Open requests

    open_data = fetch_data("""
        SELECT COUNT(*) AS open_requests
        FROM complaints
        WHERE status = 'Open'
    """)

    open_requests = open_data.iloc[0]["open_requests"]


    # KPI 4: Median resolution

    median_data = fetch_data("""
        WITH ranked_data AS (
            SELECT
                resolution_hours,
                ROW_NUMBER() OVER (
                    ORDER BY resolution_hours
                ) AS row_num,
                COUNT(*) OVER () AS total_rows
            FROM complaints
            WHERE resolution_hours IS NOT NULL
              AND resolution_hours >= 0
        )
        SELECT ROUND(AVG(resolution_hours), 2) AS median_hours
        FROM ranked_data
        WHERE row_num IN (
            FLOOR((total_rows + 1) / 2),
            FLOOR((total_rows + 2) / 2)
        )
    """)

    median_resolution = median_data.iloc[0]["median_hours"]


    # KPI 5: Above 72 hours

    delay_data = fetch_data("""
        SELECT
            ROUND(
                SUM(
                    CASE
                        WHEN resolution_hours > 72 THEN 1
                        ELSE 0
                    END
                ) * 100.0 / COUNT(*),
                2
            ) AS above_72_percentage
        FROM complaints
        WHERE resolution_hours IS NOT NULL
          AND resolution_hours >= 0
    """)

    above_72_percentage = delay_data.iloc[0]["above_72_percentage"]


    # ==========================================
    # 8. KPI CARDS
    # ==========================================

    st.markdown(
        '<div class="section-heading">✦ City at a glance</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">Key performance indicators · NYC 311</div>',
        unsafe_allow_html=True
    )

    kpis = [
        ("📨", f"{total_requests:,}", "Total Requests"),
        ("✓", f"{closure_percentage:.2f}%", "Recorded Closure"),
        ("◷", f"{open_requests:,}", "Open Requests"),
        ("⏱", f"{median_resolution:.2f} hrs", "Median Resolution"),
        ("⚡", f"{above_72_percentage:.2f}%", "Above 72 Hours")
    ]

    cols = st.columns(5)

    for col, (icon, value, label) in zip(cols, kpis):

        with col:

            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-icon">{icon}</div>
                <div class="kpi-value">{value}</div>
                <div class="kpi-label">{label}</div>
            </div>
            """, unsafe_allow_html=True)


    # ==========================================
    # 9. COMPLAINT CATEGORY ANALYSIS
    # ==========================================

    st.markdown(
        '<div class="section-heading">01 / Complaint Categories</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">The most frequently reported service issues.</div>',
        unsafe_allow_html=True
    )

    category_data = fetch_data("""
        SELECT
            complaint_type,
            COUNT(*) AS total_complaints
        FROM complaints
        WHERE complaint_type IS NOT NULL
        GROUP BY complaint_type
        ORDER BY total_complaints DESC
        LIMIT 10
    """)

    fig_category = px.bar(
        category_data.sort_values(
            "total_complaints",
            ascending=True
        ),
        x="total_complaints",
        y="complaint_type",
        orientation="h",
        text="total_complaints",
        color="total_complaints",
        color_continuous_scale=["#4256A8", "#24C6DC"],
        title="Top 10 Complaint Categories"
    )

    fig_category.update_traces(
        textposition="outside",
        marker_line_width=0
    )

    fig_category.update_layout(
        coloraxis_showscale=False,
        yaxis_title=None,
        xaxis_title="Number of Complaints"
    )

    fig_category = style_chart(fig_category, 500)

    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    st.plotly_chart(fig_category, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)


    # ==========================================
    # 10. GEOGRAPHICAL ANALYSIS
    # ==========================================

    st.markdown(
        '<div class="section-heading">02 / Geographical Insights</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">Explore complaint distribution across NYC boroughs.</div>',
        unsafe_allow_html=True
    )

    borough_data = fetch_data("""
        SELECT
            borough,
            COUNT(*) AS total_complaints
        FROM complaints
        WHERE borough IS NOT NULL
        GROUP BY borough
        ORDER BY total_complaints DESC
    """)

    col1, col2 = st.columns(2)

    with col1:

        fig_borough = px.bar(
            borough_data,
            x="borough",
            y="total_complaints",
            text="total_complaints",
            color="borough",
            color_discrete_sequence=[
                "#24C6DC", "#5875DC", "#9675E8",
                "#C17BEA", "#4DADB5", "#8195C9"
            ],
            title="Complaints by Borough"
        )

        fig_borough.update_traces(
            textposition="outside",
            marker_line_width=0
        )

        fig_borough.update_layout(
            showlegend=False,
            xaxis_title=None,
            yaxis_title="Total Complaints"
        )

        fig_borough = style_chart(fig_borough)

        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.plotly_chart(fig_borough, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)


    with col2:

        fig_borough_pie = px.pie(
            borough_data,
            names="borough",
            values="total_complaints",
            hole=0.62,
            title="Borough Complaint Share",
            color_discrete_sequence=[
                "#24C6DC", "#5875DC", "#9675E8",
                "#C17BEA", "#4DADB5", "#8195C9"
            ]
        )

        fig_borough_pie.update_traces(
            textposition="inside",
            textinfo="percent"
        )

        fig_borough_pie = style_chart(fig_borough_pie)

        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.plotly_chart(fig_borough_pie, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)


    # ==========================================
    # 11. AGENCY WORKLOAD
    # ==========================================

    st.markdown(
        '<div class="section-heading">03 / Agency Workload</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">Understand how complaint volume is distributed across city agencies.</div>',
        unsafe_allow_html=True
    )

    agency_data = fetch_data("""
        SELECT
            agency,
            COUNT(*) AS total_complaints
        FROM complaints
        WHERE agency IS NOT NULL
        GROUP BY agency
        ORDER BY total_complaints DESC
    """)

    fig_agency = px.bar(
        agency_data,
        x="agency",
        y="total_complaints",
        text="total_complaints",
        color="total_complaints",
        color_continuous_scale=["#5149A9", "#28C5DB"],
        title="Complaint Distribution Across Agencies"
    )

    fig_agency.update_traces(
        textposition="outside",
        marker_line_width=0
    )

    fig_agency.update_layout(
        coloraxis_showscale=False,
        xaxis_title=None,
        yaxis_title="Total Complaints"
    )

    fig_agency = style_chart(fig_agency)

    st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
    st.plotly_chart(fig_agency, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)


    # ==========================================
    # 12. TIME-BASED ANALYSIS
    # ==========================================

    st.markdown(
        '<div class="section-heading">04 / Time-Based Demand</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">Discover when residents report the most complaints.</div>',
        unsafe_allow_html=True
    )

    weekday_data = fetch_data("""
        SELECT
            DAYNAME(created_date) AS weekday,
            COUNT(*) AS total_complaints
        FROM complaints
        WHERE created_date IS NOT NULL
        GROUP BY DAYOFWEEK(created_date), DAYNAME(created_date)
        ORDER BY DAYOFWEEK(created_date)
    """)

    hourly_data = fetch_data("""
        SELECT
            HOUR(created_date) AS complaint_hour,
            COUNT(*) AS total_complaints
        FROM complaints
        WHERE created_date IS NOT NULL
        GROUP BY HOUR(created_date)
        ORDER BY complaint_hour
    """)

    col1, col2 = st.columns(2)

    with col1:

        fig_weekday = px.bar(
            weekday_data,
            x="weekday",
            y="total_complaints",
            text="total_complaints",
            color="total_complaints",
            color_continuous_scale=["#5149A9", "#24C6DC"],
            title="Complaints by Day of Week"
        )

        fig_weekday.update_traces(
            textposition="outside",
            marker_line_width=0
        )

        fig_weekday.update_layout(
            coloraxis_showscale=False,
            xaxis_title=None,
            yaxis_title="Total Complaints"
        )

        fig_weekday = style_chart(fig_weekday)

        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.plotly_chart(fig_weekday, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)


    with col2:

        fig_hour = px.area(
            hourly_data,
            x="complaint_hour",
            y="total_complaints",
            markers=True,
            title="Complaints by Hour",
            color_discrete_sequence=["#29C7DC"]
        )

        fig_hour.update_traces(
            fillcolor="rgba(41,199,220,0.13)",
            line=dict(width=3)
        )

        fig_hour.update_layout(
            xaxis=dict(dtick=2),
            xaxis_title="Hour of Day",
            yaxis_title="Total Complaints"
        )

        fig_hour = style_chart(fig_hour)

        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.plotly_chart(fig_hour, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)


    # ==========================================
    # 13. MONTHLY OVERVIEW
    # ==========================================

    st.markdown(
        '<div class="section-heading">05 / Monthly Overview</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">Complaint volume recorded during the available data period.</div>',
        unsafe_allow_html=True
    )

    monthly_data = fetch_data("""
        SELECT
            DATE_FORMAT(created_date, '%Y-%m') AS month,
            COUNT(*) AS total_complaints
        FROM complaints
        WHERE created_date IS NOT NULL
        GROUP BY DATE_FORMAT(created_date, '%Y-%m')
        ORDER BY month
    """)

    if not monthly_data.empty:

        month_label = pd.to_datetime(
            monthly_data.iloc[0]["month"]
        ).strftime("%B %Y")

        monthly_total = int(
            monthly_data["total_complaints"].sum()
        )

        st.markdown(f"""
        <div class="summary-card">
            <div class="eyebrow">DATA COVERAGE</div>
            <div style="font-size:25px;font-weight:700;color:white;margin:10px 0;">
                {month_label}
            </div>
            <div class="summary-number">{monthly_total:,}</div>
            <div class="summary-label">
                Total service requests recorded in the available month
            </div>
        </div>
        """, unsafe_allow_html=True)

        if len(monthly_data) == 1:

            st.markdown("""
            <div class="data-note">
                <div class="note-title">ⓘ &nbsp; DATA NOTE</div>
                <br>
                The available dataset covers December 2026 only.
                Multiple months of data are required to identify
                long-term or seasonal trends.
            </div>
            """, unsafe_allow_html=True)

        else:

            fig_monthly = px.bar(
                monthly_data,
                x="month",
                y="total_complaints",
                text="total_complaints",
                title="Monthly Complaint Volume",
                color_discrete_sequence=["#24C6DC"]
            )

            fig_monthly.update_traces(
                textposition="outside"
            )

            fig_monthly = style_chart(fig_monthly, 350)

            st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
            st.plotly_chart(fig_monthly, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)


    # ==========================================
    # 14. RESOLUTION TIME ANALYSIS
    # ==========================================

    st.markdown(
        '<div class="section-heading">06 / Resolution Performance</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-subtitle">Understand resolution-time distribution and identify potential outliers.</div>',
        unsafe_allow_html=True
    )

    resolution_data = fetch_data("""
        SELECT resolution_hours
        FROM complaints
        WHERE resolution_hours IS NOT NULL
          AND resolution_hours >= 0
    """)

    col1, col2 = st.columns(2)

    with col1:

        fig_histogram = px.histogram(
            resolution_data,
            x="resolution_hours",
            nbins=50,
            title="Distribution of Resolution Time",
            color_discrete_sequence=["#5D79E8"]
        )

        fig_histogram.update_layout(
            xaxis_title="Resolution Hours",
            yaxis_title="Number of Requests"
        )

        fig_histogram = style_chart(fig_histogram)

        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.plotly_chart(fig_histogram, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)


    with col2:

        fig_box = px.box(
            resolution_data,
            x="resolution_hours",
            title="Resolution Time Outlier Analysis",
            color_discrete_sequence=["#B77CEB"]
        )

        fig_box.update_layout(
            xaxis_title="Resolution Hours"
        )

        fig_box = style_chart(fig_box)

        st.markdown('<div class="glass-panel">', unsafe_allow_html=True)
        st.plotly_chart(fig_box, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)


    # ==========================================
    # 15. FOOTER
    # ==========================================

    st.markdown("---")

    st.markdown("""
    <div style="
        text-align:center;
        padding:20px 0;
        color:#8294BA;
        font-size:12px;
        letter-spacing:1px;
    ">
        <div style="font-size:20px;color:#DCE7FF;font-weight:700;">
            urban pulse.
        </div>
        NYC 311 COMPLAINT ANALYTICS
        <br><br>
        Built with Python · MySQL · Streamlit · Plotly
        <br>
        Data-driven insights into city service requests.
    </div>
    """, unsafe_allow_html=True)


except Exception as error:

    st.error(f"Unable to load dashboard: {error}")
