import io
import html
import numpy as np
import pandas as pd
import streamlit as st


# =========================================================
# PAGE CONFIG
# =========================================================
st.set_page_config(
    layout="wide",
    page_title="AI Marketing Copilot v3.2.1",
)

# =========================================================
# CONFIG
# =========================================================
REQUIRED_COLUMNS = [
    "date",
    "channel",
    "objective",
    "spend",
    "impression",
    "click",
    "results",
    "creative",
]

DEFAULT_BREAKDOWN_PLAN = {
    ("Facebook", "FB-Leadform"): {
        "plan_cost": 375000000.0,
        "plan_result": 1500.0,
        "plan_cp_result": 250000.0,
    },
    ("Facebook", "FB-Reach"): {
        "plan_cost": 75000000.0,
        "plan_result": 6000000.0,
        "plan_cp_result": 15.0,
    },
    ("Facebook", "FB-Leadweb"): {
        "plan_cost": 0.0,
        "plan_result": 0.0,
        "plan_cp_result": 0.0,
    },
}

# =========================================================
# CSS
# =========================================================
st.markdown(
    """
<style>
.main {
    background: linear-gradient(180deg, #edf4ff 0%, #f7fbff 100%);
}
.block-container {
    padding-top: 1.2rem;
    padding-bottom: 3rem;
    max-width: 1580px;
}
h1, h2, h3 {
    color: #0f172a;
}
.app-title-wrap {
    background: linear-gradient(90deg, #0f4cbd 0%, #2563eb 100%);
    border-radius: 24px;
    padding: 22px 26px;
    color: white;
    box-shadow: 0 14px 32px rgba(37, 99, 235, 0.20);
    margin-bottom: 18px;
}
.app-title-main {
    font-size: 30px;
    font-weight: 800;
    line-height: 1.2;
}
.app-title-sub {
    font-size: 14px;
    opacity: 0.92;
    margin-top: 6px;
}
.metric-card {
    background: linear-gradient(180deg, #ffffff 0%, #f3f8ff 100%);
    padding: 18px 20px;
    border-radius: 18px;
    border: 1px solid #dbeafe;
    box-shadow: 0 10px 25px rgba(37, 99, 235, 0.08);
}
.metric-label {
    color: #64748b;
    font-size: 14px;
    margin-bottom: 6px;
}
.metric-value {
    font-size: 24px;
    font-weight: 800;
    color: #1d4ed8;
}
.metric-sub {
    font-size: 12px;
    color: #64748b;
    margin-top: 6px;
}
.section-card {
    background: linear-gradient(180deg, #ffffff 0%, #f8fbff 100%);
    border-radius: 22px;
    padding: 18px 18px 16px 18px;
    border: 1px solid #dbeafe;
    box-shadow: 0 10px 28px rgba(37, 99, 235, 0.08);
    margin-bottom: 22px;
}
.section-header {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 16px;
    margin-bottom: 14px;
    padding: 16px 18px;
    border-radius: 18px;
    background: linear-gradient(90deg, #eff6ff 0%, #dbeafe 100%);
    border: 1px solid #bfdbfe;
}
.section-title-left {
    display: flex;
    flex-direction: column;
}
.section-kicker {
    font-size: 12px;
    font-weight: 800;
    color: #2563eb;
    text-transform: uppercase;
    letter-spacing: 0.6px;
}
.section-title-main {
    font-size: 21px;
    font-weight: 800;
    color: #1e3a8a;
    line-height: 1.2;
    margin-top: 4px;
}
.section-title-sub {
    font-size: 13px;
    color: #475569;
    margin-top: 5px;
}
.section-tag-row {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
    align-items: center;
}
.section-tag {
    padding: 7px 12px;
    border-radius: 999px;
    font-size: 12px;
    font-weight: 700;
    border: 1px solid;
    display: inline-flex;
    align-items: center;
    line-height: 1;
}
.tag-plan {
    background: #e7f5df;
    color: #417a2b;
    border-color: #9cca8a;
}
.tag-actual {
    background: #deebff;
    color: #2357b7;
    border-color: #8fb5ff;
}
.tag-achv {
    background: #ffe6c7;
    color: #a85b0f;
    border-color: #f0b16a;
}
.tag-entity {
    background: #ede9fe;
    color: #5b21b6;
    border-color: #c4b5fd;
}
.tag-trend {
    background: #ecfeff;
    color: #155e75;
    border-color: #a5f3fc;
}
.tag-ai {
    background: #eef2ff;
    color: #3730a3;
    border-color: #c7d2fe;
}
.suggestion-shell {
    margin-top: 12px;
    margin-bottom: 10px;
}
.suggestion-box {
    background: linear-gradient(180deg, #eff6ff 0%, #dbeafe 100%);
    padding: 14px 16px;
    border-radius: 14px;
    border-left: 6px solid #2563eb;
    border: 1px solid #bfdbfe;
    transition: all 0.2s ease;
}
.suggestion-box:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 20px rgba(0,0,0,0.08);
}
.suggestion-title {
    font-size: 16px;
    font-weight: 800;
    color: #1e3a8a;
}
.trend-shell {
    margin-top: 14px;
    margin-bottom: 10px;
}
.trend-box {
    background: linear-gradient(180deg, #f8fafc 0%, #eef6ff 100%);
    padding: 15px 16px;
    border-radius: 14px;
    border: 1px solid #cfe0ff;
}
.trend-title {
    font-size: 16px;
    font-weight: 800;
    color: #1e3a8a;
}
.ai-box-wrap {
    background: linear-gradient(180deg, #fafaff 0%, #eef2ff 100%);
    padding: 16px 18px;
    border-radius: 16px;
    border: 1px solid #c7d2fe;
    margin-top: 14px;
    margin-bottom: 12px;
}
.ai-box-title {
    font-size: 15px;
    font-weight: 800;
    color: #3730a3;
    margin-bottom: 8px;
}
.filter-card {
    background: linear-gradient(180deg, #ffffff 0%, #f3f8ff 100%);
    border-radius: 18px;
    padding: 14px 16px;
    border: 1px solid #dbeafe;
    box-shadow: 0 8px 20px rgba(37, 99, 235, 0.06);
    margin-bottom: 18px;
}
.export-card {
    background: linear-gradient(180deg, #eff6ff 0%, #dbeafe 100%);
    border-radius: 18px;
    padding: 14px 16px;
    border: 1px solid #bfdbfe;
    box-shadow: 0 8px 20px rgba(37, 99, 235, 0.06);
    margin-bottom: 18px;
}
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #eaf3ff 0%, #f5f9ff 100%);
}
[data-testid="stFileUploader"] {
    background: rgba(255,255,255,0.85);
    border-radius: 16px;
    padding: 10px;
    border: 1px solid #dbeafe;
}
div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div,
[data-testid="stDateInputField"] {
    border-radius: 12px !important;
}
.breakdown-wrap {
    overflow-x: auto;
    border-radius: 18px;
    border: 1px solid #d6e4ff;
    box-shadow: 0 8px 24px rgba(37, 99, 235, 0.08);
    background: white;
}
.breakdown-table {
    width: 100%;
    min-width: 1250px;
    border-collapse: collapse;
    font-size: 14px;
}
.breakdown-table th,
.breakdown-table td {
    border: 1px solid #cbd5e1;
    padding: 10px 12px;
    text-align: right;
    white-space: nowrap;
}
.breakdown-table th:first-child,
.breakdown-table td:first-child,
.breakdown-table th:nth-child(2),
.breakdown-table td:nth-child(2) {
    text-align: left;
}
.breakdown-table .head-left,
.breakdown-table .head-plan,
.breakdown-table .sub-plan {
    background: #6da84d;
    color: white;
    font-weight: 800;
    text-align: center !important;
}
.breakdown-table .head-actual,
.breakdown-table .sub-actual {
    background: #3d78d8;
    color: white;
    font-weight: 800;
    text-align: center !important;
}
.breakdown-table .head-achv,
.breakdown-table .sub-achv {
    background: #e7963a;
    color: white;
    font-weight: 800;
    text-align: center !important;
}
.breakdown-table tbody tr td {
    background: #f8fafc;
}
.breakdown-table tbody tr:nth-child(even) td {
    background: #f1f5f9;
}
.breakdown-table .channel-cell {
    font-weight: 700;
    background: #eef2f7 !important;
}
.breakdown-table .good {
    background: #cfead6 !important;
}
.breakdown-table .mid {
    background: #fde9b7 !important;
}
.breakdown-table .bad {
    background: #f4cccc !important;
}
.breakdown-table .empty {
    color: #94a3b8;
}
.pretty-table-note {
    font-size: 12px;
    color: #64748b;
    margin-top: -2px;
    margin-bottom: 10px;
}
.small-note {
    font-size: 12px;
    color: #64748b;
}
hr {
    border: none;
    border-top: 1px solid #dbeafe;
    margin: 1rem 0;
}
</style>
""",
    unsafe_allow_html=True,
)

# =========================================================
# BASIC HELPERS
# =========================================================
def safe_div(a, b):
    a = pd.to_numeric(a, errors="coerce")
    b = pd.to_numeric(b, errors="coerce")
    return np.where(b == 0, np.nan, a / b)

def safe_div_scalar(a, b):
    a = pd.to_numeric(a, errors="coerce")
    b = pd.to_numeric(b, errors="coerce")
    if pd.isna(b) or b == 0:
        return np.nan
    return a / b

def fmt(x):
    return "-" if pd.isna(x) else f"{x:,.0f}"

def fmt_pct(x):
    return "-" if pd.isna(x) else f"{x * 100:.2f}%"

def normalize_text(x):
    if pd.isna(x):
        return ""
    return str(x).strip()

def read_uploaded_file(file):
    file_name = file.name.lower()
    if file_name.endswith(".csv"):
        return pd.read_csv(file)
    return pd.read_excel(file)

def validate_columns(df):
    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        st.error("File của bạn đang thiếu các cột bắt buộc:")
        st.write(missing)
        st.info("Các cột cần có là: " + ", ".join(REQUIRED_COLUMNS))
        return False
    return True

def get_quantiles(series):
    clean = pd.to_numeric(series, errors="coerce").dropna()
    if clean.empty:
        return np.nan, np.nan
    return clean.quantile(0.33), clean.quantile(0.66)

def get_main_objective_df(df):
    if df.empty:
        return df.copy()
    return df[~df["objective"].astype(str).str.lower().str.contains("reach", na=False)].copy()

def metric_card(title, value, sub_text=""):
    sub_html = f'<div class="metric-sub">{html.escape(sub_text)}</div>' if sub_text else ""
    return f"""
    <div class="metric-card">
        <div class="metric-label">{html.escape(title)}</div>
        <div class="metric-value">{html.escape(value)}</div>
        {sub_html}
    </div>
    """

def render_section_header(table_no, title, subtitle="", tags=None):
    tags = tags or []
    tag_html = "".join(
        [f'<div class="section-tag {tag_type}">{html.escape(tag_label)}</div>' for tag_type, tag_label in tags]
    )
    html_block = f"""
    <div class="section-header">
        <div class="section-title-left">
            <div class="section-kicker">Table {html.escape(str(table_no))}</div>
            <div class="section-title-main">{html.escape(title)}</div>
            <div class="section-title-sub">{html.escape(subtitle)}</div>
        </div>
        <div class="section-tag-row">{tag_html}</div>
    </div>
    """
    st.markdown(html_block, unsafe_allow_html=True)

def render_ai_markdown_box(title, body):
    st.markdown(
        f"""
        <div class="ai-box-wrap">
            <div class="ai-box-title">{html.escape(title)}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(body)

def suggestion_label_cell(label):
    if label == "Scale":
        return "background-color:#d4edda; font-weight:700; color:#166534"
    if label == "Keep":
        return "background-color:#facc15; font-weight:700; color:#713f12"
    if label == "Test Angle/Pillar":
        return "background-color:#fef3c7; font-weight:700; color:#92400e"
    if label == "Turn Off":
        return "background-color:#f8d7da; font-weight:700; color:#991b1b"
    return ""

def make_entity_name(row, name_columns):
    return " x ".join([str(row[col]) for col in name_columns])


# =========================================================
# SESSION / SIGNATURE HELPERS
# =========================================================
def reset_local_insights():
    for key in [
        "local_exec_text",
        "local_creative_text",
        "local_audience_text",
        "local_ca_text",
    ]:
        st.session_state[key] = ""

def build_analysis_signature(
    file_name,
    selected_objectives,
    selected_channels,
    start_date,
    end_date,
    plan_cost,
    plan_impression,
    plan_click,
    plan_lead,
    plan_cpl,
    breakdown_plan,
):
    breakdown_items = sorted(
        [
            (
                str(k[0]),
                str(k[1]),
                float(v.get("plan_cost", 0) or 0),
                float(v.get("plan_result", 0) or 0),
                float(v.get("plan_cp_result", 0) or 0),
            )
            for k, v in breakdown_plan.items()
        ]
    )

    return (
        str(file_name),
        tuple(sorted([str(x) for x in selected_objectives])),
        tuple(sorted([str(x) for x in selected_channels])),
        str(start_date),
        str(end_date),
        float(plan_cost),
        float(plan_impression),
        float(plan_click),
        float(plan_lead),
        float(plan_cpl),
        tuple(breakdown_items),
    )


# =========================================================
# SAFE RENDER BOXES
# =========================================================
def render_simple_suggestions(title, suggestions):
    items = [str(x).strip() for x in suggestions if x and str(x).strip()]
    if not items:
        return

    st.markdown(
        f"""
        <div class="suggestion-shell">
            <div class="suggestion-box">
                <div class="suggestion-title">{html.escape(title)}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    for item in items:
        st.markdown(f"- {item}")

def render_trend_insight(title, insights):
    items = [str(x).strip() for x in insights if x and str(x).strip()]
    if not items:
        return

    st.markdown(
        f"""
        <div class="trend-shell">
            <div class="trend-box">
                <div class="trend-title">{html.escape(title)}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    for item in items:
        st.markdown(f"- {item}")

def render_grouped_suggestions(entity_df, name_columns, top_n=4):
    if entity_df is None or entity_df.empty or "Suggest" not in entity_df.columns:
        return

    scale_df = entity_df[entity_df["Suggest"] == "Scale"].copy()
    keep_df = entity_df[entity_df["Suggest"].isin(["Keep", "Test Angle/Pillar"])].copy()
    off_df = entity_df[entity_df["Suggest"] == "Turn Off"].copy()

    if not scale_df.empty:
        if "Priority Score" in scale_df.columns:
            scale_df = scale_df.sort_values(["Priority Score", "lead"], ascending=[False, False], na_position="last")
        else:
            scale_df = scale_df.sort_values(["lead", "spend"], ascending=[False, True], na_position="last")

    if not keep_df.empty:
        if "Priority Score" in keep_df.columns:
            keep_df = keep_df.sort_values(["Priority Score", "lead"], ascending=[False, False], na_position="last")
        else:
            keep_df = keep_df.sort_values(["lead", "spend"], ascending=[False, False], na_position="last")

    if not off_df.empty:
        if "Priority Score" in off_df.columns:
            off_df = off_df.sort_values(["Priority Score", "spend"], ascending=[False, False], na_position="last")
        else:
            off_df = off_df.sort_values(["spend", "CPL"], ascending=[False, False], na_position="last")

    def render_one_box(title, color, df_box):
        if df_box.empty:
            return

        st.markdown(
            f"""
            <div class="suggestion-shell">
                <div class="suggestion-box" style="border-left:6px solid {color};">
                    <div class="suggestion-title">{html.escape(title)}</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        for _, row in df_box.head(top_n).iterrows():
            name = make_entity_name(row, name_columns)
            why = str(row.get("Why", "")).strip()
            st.markdown(f"- **{name}**: {why}")

    render_one_box("🟢 Nhóm nên Scale", "#16a34a", scale_df)
    render_one_box("🟡 Nhóm nên Giữ / Test", "#ca8a04", keep_df)
    render_one_box("🔴 Nhóm nên Tắt", "#dc2626", off_df)


# =========================================================
# COLOR RULES
# =========================================================
def achv_color_high_good(x):
    if pd.isna(x):
        return ""
    if x >= 1:
        return "background-color:#d4edda"
    if x >= 0.8:
        return "background-color:#fff3cd"
    return "background-color:#f8d7da"

def achv_color_low_good(x):
    if pd.isna(x):
        return ""
    if x <= 1:
        return "background-color:#d4edda"
    if x <= 1.2:
        return "background-color:#fff3cd"
    return "background-color:#f8d7da"

def style_cost_3color(value, q1, q2):
    if pd.isna(value):
        return ""
    if value <= q1:
        return "background-color:#d4edda"
    if value <= q2:
        return "background-color:#fff3cd"
    return "background-color:#f8d7da"

def style_high_good_3color(value, q1, q2):
    if pd.isna(value):
        return ""
    if value >= q2:
        return "background-color:#d4edda"
    if value >= q1:
        return "background-color:#fff3cd"
    return "background-color:#f8d7da"

def style_cpl_vs_plan(value, plan_value):
    if pd.isna(value) or pd.isna(plan_value) or plan_value == 0:
        return ""
    if value <= plan_value * 0.8:
        return "background-color:#d4edda"
    if value <= plan_value:
        return "background-color:#fff3cd"
    return "background-color:#f8d7da"

def achv_class_high_good(x):
    if pd.isna(x):
        return "empty"
    if x >= 1:
        return "good"
    if x >= 0.8:
        return "mid"
    return "bad"

def achv_class_low_good(x):
    if pd.isna(x):
        return "empty"
    if x <= 1:
        return "good"
    if x <= 1.2:
        return "mid"
    return "bad"


# =========================================================
# DISPLAY-SAFE STYLER HELPERS
# =========================================================
def build_display_style(display_df, raw_df, cost_q1, cost_q2, lead_q1, lead_q2, cr_q1, cr_q2, plan_cpl):
    s = pd.DataFrame("", index=display_df.index, columns=display_df.columns)

    for i in display_df.index:
        if "spend" in display_df.columns:
            s.loc[i, "spend"] = style_cost_3color(raw_df.loc[i, "spend"], cost_q1, cost_q2)
        if "lead" in display_df.columns:
            s.loc[i, "lead"] = style_high_good_3color(raw_df.loc[i, "lead"], lead_q1, lead_q2)
        if "CR" in display_df.columns:
            s.loc[i, "CR"] = style_high_good_3color(raw_df.loc[i, "CR"], cr_q1, cr_q2)
        if "CPL" in display_df.columns:
            s.loc[i, "CPL"] = style_cpl_vs_plan(raw_df.loc[i, "CPL"], plan_cpl)
        if "Suggest" in display_df.columns:
            s.loc[i, "Suggest"] = suggestion_label_cell(raw_df.loc[i, "Suggest"])

    return s


# =========================================================
# BREAKDOWN HTML TABLE
# =========================================================
def render_breakdown_html_table(df):
    if df.empty:
        st.info("Không có dữ liệu breakdown.")
        return

    html_table = """
    <div class="breakdown-wrap">
    <table class="breakdown-table">
        <thead>
            <tr>
                <th class="head-left" rowspan="2">Channel</th>
                <th class="head-left" rowspan="2">Objective</th>
                <th class="head-plan" colspan="3">Planning</th>
                <th class="head-actual" colspan="3">Actual</th>
                <th class="head-achv" colspan="3">Achievement</th>
            </tr>
            <tr>
                <th class="sub-plan">Cost</th>
                <th class="sub-plan">Result</th>
                <th class="sub-plan">CP_Result</th>
                <th class="sub-actual">Cost</th>
                <th class="sub-actual">Result</th>
                <th class="sub-actual">CP_Result</th>
                <th class="sub-achv">Cost</th>
                <th class="sub-achv">Result</th>
                <th class="sub-achv">CP_Result</th>
            </tr>
        </thead>
        <tbody>
    """

    grouped = list(df.groupby("Channel", dropna=False))
    for channel, channel_df in grouped:
        row_count = len(channel_df)
        for idx, (_, row) in enumerate(channel_df.iterrows()):
            html_table += "<tr>"
            if idx == 0:
                html_table += f'<td class="channel-cell" rowspan="{row_count}">{html.escape(str(channel))}</td>'

            html_table += f"<td>{html.escape(str(row['Objective']))}</td>"

            for col in ["Plan Cost", "Plan Result", "Plan CP_Result"]:
                val = row[col]
                cell_text = fmt(val)
                extra_class = "empty" if pd.isna(val) else ""
                html_table += f'<td class="{extra_class}">{cell_text}</td>'

            for col in ["Actual Cost", "Actual Result", "Actual CP_Result"]:
                val = row[col]
                cell_text = fmt(val)
                extra_class = "empty" if pd.isna(val) else ""
                html_table += f'<td class="{extra_class}">{cell_text}</td>'

            achv_cost_class = achv_class_low_good(row["Achv Cost"])
            achv_result_class = achv_class_high_good(row["Achv Result"])
            achv_cp_class = achv_class_low_good(row["Achv CP_Result"])

            html_table += f'<td class="{achv_cost_class}">{fmt_pct(row["Achv Cost"])}</td>'
            html_table += f'<td class="{achv_result_class}">{fmt_pct(row["Achv Result"])}</td>'
            html_table += f'<td class="{achv_cp_class}">{fmt_pct(row["Achv CP_Result"])}</td>'
            html_table += "</tr>"

    html_table += "</tbody></table></div>"
    st.markdown(html_table, unsafe_allow_html=True)


# =========================================================
# PLAN CONTEXT
# =========================================================
def build_full_funnel_plan_context(
    selected_objectives,
    objective_options,
    filtered_df,
    breakdown_plan,
    plan_cost,
    plan_impression,
    plan_click,
    plan_lead,
    plan_cpl,
):
    ff_plan = {
        "cost": plan_cost,
        "impression": plan_impression,
        "click": plan_click,
        "lead": plan_lead,
        "cpl": plan_cpl,
    }

    if set(selected_objectives) == set(objective_options):
        return ff_plan

    pairs = (
        filtered_df[["channel", "objective"]]
        .drop_duplicates()
        .itertuples(index=False, name=None)
    )

    relevant = []
    for channel_name, objective_name in pairs:
        key = (channel_name, objective_name)
        if key in breakdown_plan:
            relevant.append(
                {
                    "channel": channel_name,
                    "objective": objective_name,
                    "plan_cost": breakdown_plan[key]["plan_cost"],
                    "plan_result": breakdown_plan[key]["plan_result"],
                    "plan_cp_result": breakdown_plan[key]["plan_cp_result"],
                }
            )

    if not relevant:
        return ff_plan

    rel_df = pd.DataFrame(relevant)
    total_plan_cost = rel_df["plan_cost"].sum()
    total_plan_result = rel_df["plan_result"].sum()
    all_lead_objectives = all("lead" in str(x).lower() for x in rel_df["objective"])

    ff_plan["cost"] = total_plan_cost

    if all_lead_objectives:
        ff_plan["lead"] = total_plan_result
        ff_plan["cpl"] = safe_div_scalar(total_plan_cost, total_plan_result)
        ff_plan["impression"] = np.nan
        ff_plan["click"] = np.nan
    else:
        ff_plan["impression"] = total_plan_result
        ff_plan["lead"] = np.nan
        ff_plan["click"] = np.nan
        ff_plan["cpl"] = safe_div_scalar(total_plan_cost, total_plan_result)

    return ff_plan


# =========================================================
# RECOMMENDATION LOGIC
# =========================================================
def decide_action_detail(cpl, plan_cpl, spend, lead, spend_q1, spend_q2, lead_q1, lead_q2):
    spend = pd.to_numeric(spend, errors="coerce")
    lead = pd.to_numeric(lead, errors="coerce")
    cpl = pd.to_numeric(cpl, errors="coerce")
    plan_cpl = pd.to_numeric(plan_cpl, errors="coerce")

    if pd.isna(lead) or lead <= 0:
        if pd.notna(plan_cpl) and plan_cpl > 0 and pd.notna(spend):
            if spend < plan_cpl * 1.5:
                return "Keep", "Chưa có lead nhưng spend vẫn còn thấp hơn ngưỡng rủi ro. Nên theo dõi thêm trước khi kết luận."
            return "Turn Off", "Đã spend vượt 1.5x CPL plan nhưng chưa tạo lead. Đây là vùng lãng phí rõ ràng, nên tắt để tránh mất thêm ngân sách."
        return "Keep", "Chưa có lead và dữ liệu chưa đủ mạnh. Nên theo dõi thêm."

    if pd.isna(cpl) or pd.isna(plan_cpl) or plan_cpl == 0:
        return "Keep", "Đã có lead nhưng chưa đủ benchmark plan để kết luận mạnh. Nên tiếp tục theo dõi thêm."

    efficiency_good = cpl <= plan_cpl
    lead_high = pd.notna(lead_q2) and lead >= lead_q2
    spend_high = pd.notna(spend_q2) and spend >= spend_q2
    scale_high = lead_high or spend_high

    if efficiency_good and not scale_high:
        return "Scale", "CPL đang tốt hơn plan trong khi volume chưa quá lớn. Đây là nhóm phù hợp để tăng ngân sách theo từng nấc."
    if efficiency_good and scale_high:
        return "Keep", "Nhóm này vừa có volume vừa giữ được efficiency. Nên giữ ổn định, scale có kiểm soát và chuẩn bị backup test."
    if (not efficiency_good) and scale_high:
        return "Test Angle/Pillar", "Nhóm này đã có volume nhưng CPL đang cao hơn plan. Nên giữ có chọn lọc và tối ưu thêm angle, pillar hoặc message."
    return "Turn Off", "Nhóm này chưa chứng minh được hiệu quả lẫn khả năng scale. Nên tắt để dồn ngân sách sang nhóm tốt hơn."

def generate_full_funnel_suggestions(ff):
    suggestions = []

    def get_value(metric_name):
        row = ff[ff["Metric"] == metric_name]
        if row.empty:
            return np.nan
        return row["Achievement"].values[0]

    cost_achv = get_value("Cost")
    lead_achv = get_value("Lead")
    cpl_achv = get_value("CPL")

    if pd.notna(cost_achv):
        if cost_achv < 0.8:
            suggestions.append("Cost đang thấp hơn plan khá nhiều. Nếu efficiency vẫn tốt, bạn vẫn còn room để tăng ngân sách vào nhóm hiệu quả.")
        elif cost_achv <= 1:
            suggestions.append("Cost đang nằm trong vùng an toàn so với plan tổng.")
        else:
            suggestions.append("Cost đang vượt plan, cần kiểm tra xem volume lead có tăng tương xứng hay chỉ tăng spend.")

    if pd.notna(lead_achv):
        if lead_achv < 0.8:
            suggestions.append("Lead đang dưới plan khá nhiều. Nên rà soát lại tầng tạo chuyển đổi như audience, creative và landing flow.")
        elif lead_achv < 1:
            suggestions.append("Lead chưa đạt plan hoàn toàn, nên ưu tiên dồn ngân sách sang nhóm đang có CPL tốt.")
        else:
            suggestions.append("Lead đã đạt hoặc vượt plan, có thể tối ưu thêm theo hướng nâng chất lượng và giữ stability.")

    if pd.notna(cpl_achv):
        if cpl_achv < 1:
            suggestions.append("CPL đang tốt hơn plan, đây là tín hiệu tích cực để cân nhắc scale có chọn lọc.")
        elif cpl_achv <= 1.2:
            suggestions.append("CPL đang hơi cao hơn plan, nên test thêm creative, audience hoặc điều chỉnh phân bổ ngân sách.")
        else:
            suggestions.append("CPL đang kém hơn plan khá rõ, nên ưu tiên cắt nhóm spend cao nhưng chuyển đổi yếu.")

    return suggestions

def generate_breakdown_suggestions(breakdown):
    suggestions = []
    if breakdown.empty:
        return suggestions

    valid_result = breakdown.dropna(subset=["Achv Result"])
    if not valid_result.empty:
        top_result = valid_result.sort_values("Achv Result", ascending=False).iloc[0]
        suggestions.append(
            f'Nhóm "{top_result["Channel"]} - {top_result["Objective"]}" đang đạt Result tốt nhất ({fmt_pct(top_result["Achv Result"])}).'
        )

    valid_eff = breakdown.dropna(subset=["Achv CP_Result"])
    if not valid_eff.empty:
        top_eff = valid_eff.sort_values("Achv CP_Result", ascending=True).iloc[0]
        suggestions.append(
            f'Nhóm "{top_eff["Channel"]} - {top_eff["Objective"]}" có CP_Result tốt nhất so với plan ({fmt_pct(top_eff["Achv CP_Result"])}).'
        )

    weak_result = breakdown.dropna(subset=["Achv Result"])
    if not weak_result.empty:
        weak_row = weak_result.sort_values("Achv Result", ascending=True).iloc[0]
        suggestions.append(
            f'Nhóm "{weak_row["Channel"]} - {weak_row["Objective"]}" đang yếu nhất về Result ({fmt_pct(weak_row["Achv Result"])}), nên kiểm tra lại execution của nhóm này trước.'
        )

    return suggestions

def generate_timeline_suggestions(tl):
    if tl.empty:
        return []

    suggestions = []
    tmp = tl.copy().replace([np.inf, -np.inf], np.nan)

    best_lead = tmp.dropna(subset=["lead"])
    if not best_lead.empty:
        row = best_lead.sort_values("lead", ascending=False).iloc[0]
        suggestions.append(f'Ngày {row["date_str"]} tạo ra lead cao nhất ({fmt(row["lead"])}).')

    best_cpl = tmp.dropna(subset=["CPL"])
    if not best_cpl.empty:
        row = best_cpl.sort_values("CPL", ascending=True).iloc[0]
        suggestions.append(f'Ngày {row["date_str"]} có CPL tốt nhất ({fmt(row["CPL"])}).')

    worst_cpl = tmp.dropna(subset=["CPL"])
    if not worst_cpl.empty:
        row = worst_cpl.sort_values("CPL", ascending=False).iloc[0]
        suggestions.append(f'Ngày {row["date_str"]} có CPL cao nhất ({fmt(row["CPL"])}), nên kiểm tra biến động creative, target hoặc pacing ngân sách.')

    return suggestions


# =========================================================
# TREND INSIGHT
# =========================================================
def get_trend_status(series, higher_is_better=True):
    clean = pd.Series(series).replace([np.inf, -np.inf], np.nan).dropna()
    if len(clean) < 5:
        return None

    window = min(3, max(2, len(clean) // 3))
    start_avg = clean.iloc[:window].mean()
    end_avg = clean.iloc[-window:].mean()

    if pd.isna(start_avg) or pd.isna(end_avg) or start_avg == 0:
        return None

    delta = (end_avg - start_avg) / abs(start_avg)

    if higher_is_better:
        if delta >= 0.12:
            return "improving"
        if delta <= -0.12:
            return "declining"
        return "stable"

    if delta <= -0.12:
        return "improving"
    if delta >= 0.12:
        return "declining"
    return "stable"

def detect_volatility(series):
    clean = pd.Series(series).replace([np.inf, -np.inf], np.nan).dropna()
    if len(clean) < 5:
        return False
    mean_val = clean.mean()
    std_val = clean.std()
    if pd.isna(mean_val) or mean_val == 0 or pd.isna(std_val):
        return False
    cv = std_val / abs(mean_val)
    return cv >= 0.35

def generate_trend_insights(tl):
    if tl.empty or len(tl) < 5:
        return ["Chưa đủ dữ liệu timeline để kết luận xu hướng rõ ràng. Nên có ít nhất khoảng 5 ngày dữ liệu để đọc trend tốt hơn."]

    insights = []

    lead_status = get_trend_status(tl["lead"], higher_is_better=True)
    cpl_status = get_trend_status(tl["CPL"], higher_is_better=False)
    cr_status = get_trend_status(tl["CR"], higher_is_better=True)
    cost_status = get_trend_status(tl["spend"], higher_is_better=False)
    click_status = get_trend_status(tl["click"], higher_is_better=True)

    if lead_status == "improving":
        insights.append("Lead đang có xu hướng tăng ở giai đoạn gần đây, cho thấy volume đầu ra đang đi lên.")
    elif lead_status == "declining":
        insights.append("Lead đang giảm so với đầu kỳ, nên rà soát lại creative, audience hoặc phân bổ ngân sách.")
    else:
        insights.append("Lead đang khá đi ngang, chưa thấy xu hướng tăng rõ rệt.")

    if cpl_status == "improving":
        insights.append("CPL đang cải thiện dần, nghĩa là efficiency đang tốt hơn theo thời gian.")
    elif cpl_status == "declining":
        insights.append("CPL đang xấu đi ở giai đoạn gần đây, cần kiểm tra nguy cơ scale kém hiệu quả.")
    else:
        insights.append("CPL đang tương đối ổn định, chưa có biến động quá mạnh theo trend tổng thể.")

    if cr_status == "improving":
        insights.append("CR có xu hướng tốt lên, đây là tín hiệu tích cực về chất lượng traffic hoặc chuyển đổi.")
    elif cr_status == "declining":
        insights.append("CR đang giảm dần, nên kiểm tra landing flow, content message hoặc chất lượng target.")
    else:
        insights.append("CR đang khá ổn định, chưa thấy dấu hiệu thay đổi lớn.")

    if cost_status == "declining":
        insights.append("Cost đang tăng nhanh hơn giai đoạn đầu. Cần kiểm tra xem lead có tăng tương xứng hay không.")
    elif cost_status == "improving":
        insights.append("Cost đang được kiểm soát tốt hơn so với giai đoạn đầu.")
    else:
        insights.append("Cost đang ở trạng thái tương đối ổn định theo thời gian.")

    if lead_status == "improving" and cpl_status == "declining":
        insights.append("Lead đang tăng nhưng CPL cũng xấu đi. Đây là dấu hiệu volume tăng nhờ spend, nhưng efficiency chưa chắc cải thiện tương ứng.")
    elif lead_status == "declining" and cpl_status == "declining":
        insights.append("Cả lead và CPL đều đang đi theo hướng xấu. Đây là tín hiệu cần xử lý sớm, không chỉ đơn thuần là biến động ngắn hạn.")
    elif click_status == "improving" and cr_status == "declining":
        insights.append("Click đang tăng nhưng CR lại giảm, cho thấy vấn đề có thể nằm ở chất lượng traffic hoặc tầng chuyển đổi sau click.")

    if detect_volatility(tl["lead"]):
        insights.append("Lead biến động khá mạnh giữa các ngày, performance chưa thực sự ổn định.")
    if detect_volatility(tl["CPL"]):
        insights.append("CPL dao động lớn giữa các ngày. Nên kiểm tra creative fatigue, target hoặc cách pacing ngân sách.")

    top_spend_day = tl.dropna(subset=["spend"])
    if not top_spend_day.empty:
        row = top_spend_day.sort_values("spend", ascending=False).iloc[0]
        insights.append(f'Ngày {row["date_str"]} là ngày spend cao nhất ({fmt(row["spend"])}), nên đối chiếu kỹ thêm với lead và CPL của ngày này.')

    return insights[:7]


# =========================================================
# ENTITY DETAIL / PRIORITY HELPERS
# =========================================================
def get_entity_timeseries(raw_df, name_columns, row):
    temp = raw_df.copy()
    for col in name_columns:
        temp = temp[temp[col] == row[col]]

    if temp.empty:
        return pd.DataFrame()

    ts = (
        temp.groupby("date", dropna=False)
        .agg({
            "spend": "sum",
            "lead": "sum",
            "click": "sum",
            "impression": "sum",
        })
        .reset_index()
        .dropna(subset=["date"])
        .sort_values("date")
    )

    if ts.empty:
        return ts

    ts["CPL"] = safe_div(ts["spend"], ts["lead"])
    ts["CR"] = safe_div(ts["lead"], ts["click"])
    return ts

def get_entity_trend_phrase(raw_df, name_columns, row):
    ts = get_entity_timeseries(raw_df, name_columns, row)
    if ts.empty or len(ts) < 4:
        return "chưa đủ dữ liệu trend để kết luận rõ"

    cpl_status = get_trend_status(ts["CPL"], higher_is_better=False)
    lead_status = get_trend_status(ts["lead"], higher_is_better=True)

    phrases = []

    if cpl_status == "improving":
        phrases.append("CPL đang giảm dần")
    elif cpl_status == "declining":
        phrases.append("CPL đang tăng dần")
    else:
        phrases.append("CPL đang khá ổn định")

    if lead_status == "improving":
        phrases.append("lead đang tăng dần")
    elif lead_status == "declining":
        phrases.append("lead đang giảm dần")

    return ", ".join(phrases)

def add_entity_impact_metrics(entity_df, total_spend, total_lead, plan_cpl):
    if entity_df is None or entity_df.empty:
        return entity_df

    out = entity_df.copy()
    out["Spend Share"] = safe_div(out["spend"], total_spend)
    out["Lead Share"] = safe_div(out["lead"], total_lead)

    if pd.notna(plan_cpl) and plan_cpl > 0:
        out["CPL Gap"] = safe_div(out["CPL"], plan_cpl) - 1
    else:
        out["CPL Gap"] = np.nan

    out["Waste Score"] = np.where(
        pd.to_numeric(out["CPL Gap"], errors="coerce").fillna(0) > 0,
        out["spend"] * pd.to_numeric(out["CPL Gap"], errors="coerce").fillna(0),
        0,
    )

    out["Scale Score"] = np.where(
        (pd.to_numeric(out["CPL"], errors="coerce").fillna(np.inf) <= plan_cpl) if pd.notna(plan_cpl) and plan_cpl > 0 else False,
        out["lead"].fillna(0) * (1 - np.minimum(pd.to_numeric(out["Spend Share"], errors="coerce").fillna(0), 1)),
        0,
    )

    out["Priority Score"] = 0.0
    out.loc[out["Suggest"] == "Turn Off", "Priority Score"] = out["Waste Score"]
    out.loc[out["Suggest"] == "Scale", "Priority Score"] = out["Scale Score"]
    out.loc[out["Suggest"].isin(["Keep", "Test Angle/Pillar"]), "Priority Score"] = out["spend"].fillna(0) * 0.3 + out["lead"].fillna(0)
    return out

def get_priority_entity(entity_df, suggest_labels, sort_column="Priority Score"):
    if entity_df is None or entity_df.empty or "Suggest" not in entity_df.columns:
        return None
    tmp = entity_df[entity_df["Suggest"].isin(suggest_labels)].copy()
    if tmp.empty:
        return None
    if sort_column in tmp.columns:
        return tmp.sort_values(sort_column, ascending=False, na_position="last").iloc[0]
    return tmp.iloc[0]

def get_biggest_waster(entity_df):
    if entity_df is None or entity_df.empty:
        return None
    tmp = entity_df.copy()
    if "Waste Score" in tmp.columns:
        tmp = tmp.sort_values(["Waste Score", "spend"], ascending=[False, False], na_position="last")
        if not tmp.empty and pd.to_numeric(tmp.iloc[0]["Waste Score"], errors="coerce") > 0:
            return tmp.iloc[0]
    if "Suggest" in tmp.columns:
        tmp = tmp[tmp["Suggest"] == "Turn Off"]
        if not tmp.empty:
            return tmp.sort_values(["spend", "CPL"], ascending=[False, False], na_position="last").iloc[0]
    return None

def get_best_scaler(entity_df):
    if entity_df is None or entity_df.empty:
        return None
    tmp = entity_df.copy()
    if "Scale Score" in tmp.columns:
        tmp2 = tmp[tmp["Suggest"] == "Scale"].copy() if "Suggest" in tmp.columns else tmp.copy()
        if not tmp2.empty:
            return tmp2.sort_values(["Scale Score", "lead"], ascending=[False, False], na_position="last").iloc[0]
    if "Suggest" in tmp.columns:
        tmp = tmp[tmp["Suggest"] == "Scale"]
        if not tmp.empty:
            return tmp.sort_values(["lead", "CPL"], ascending=[False, True], na_position="last").iloc[0]
    return None

def get_entity_contribution_text(row, name_columns):
    if row is None:
        return ""
    name = " x ".join([str(row[c]) for c in name_columns])
    spend_share = fmt_pct(row["Spend Share"]) if "Spend Share" in row.index else "-"
    lead_share = fmt_pct(row["Lead Share"]) if "Lead Share" in row.index else "-"
    return f'"{name}" đang chiếm {spend_share} spend và đóng góp {lead_share} lead.'

def get_main_driver_summary(ff, tl):
    def get_ff(metric_name, column_name="Achievement"):
        row = ff[ff["Metric"] == metric_name]
        if row.empty:
            return np.nan
        return row[column_name].values[0]

    lead_achv = get_ff("Lead")
    cpl_achv = get_ff("CPL")
    cost_achv = get_ff("Cost")

    if pd.notna(lead_achv) and pd.notna(cpl_achv):
        if lead_achv < 1 and cpl_achv <= 1:
            return "Volume lead chưa đạt plan dù CPL vẫn đang tốt. Vấn đề chính có vẻ nằm ở việc chưa scale đủ ngân sách vào nhóm hiệu quả."
        if lead_achv >= 1 and cpl_achv > 1:
            return "Lead đã đạt plan nhưng efficiency đang yếu đi. Tăng trưởng hiện tại có thể đang được mua bằng chi phí cao hơn."
        if lead_achv < 1 and cpl_achv > 1:
            return "Cả volume và efficiency đều chưa đạt. Đây không còn là vấn đề riêng của scale mà là vấn đề chất lượng execution tổng thể."
        if lead_achv >= 1 and cpl_achv <= 1:
            return "Account đang cân bằng tốt giữa volume và efficiency. Trọng tâm nên là giữ stability và scale có chọn lọc."

    lead_status = get_trend_status(tl["lead"], higher_is_better=True) if not tl.empty else None
    cpl_status = get_trend_status(tl["CPL"], higher_is_better=False) if not tl.empty else None

    if lead_status == "declining" and cpl_status == "declining":
        return "Giai đoạn gần đây cho thấy cả lead lẫn CPL đều xấu đi, nên ưu tiên xử lý hiệu suất trước khi nghĩ tới scale."
    if lead_status == "declining":
        return "Driver xấu chính hiện tại là volume lead đang suy yếu theo thời gian."
    if cpl_status == "declining":
        return "Driver xấu chính hiện tại là efficiency đang giảm, thể hiện qua CPL có xu hướng tăng."
    if pd.notna(cost_achv) and cost_achv > 1:
        return "Ngân sách đang chạy vượt plan, nên trọng tâm là kiểm tra phần spend tăng thêm có tạo ra output tương xứng hay không."
    return "Chưa có một driver áp đảo tuyệt đối; nên đọc kết hợp giữa timeline và entity-level để ưu tiên hành động."

def get_priority_actions(ff, cr=None, aud=None, ca=None):
    actions = []

    best_scale_combo = get_best_scaler(ca)
    best_scale_creative = get_best_scaler(cr)
    best_scale_audience = get_best_scaler(aud)

    biggest_waster_combo = get_biggest_waster(ca)
    biggest_waster_creative = get_biggest_waster(cr)
    biggest_waster_audience = get_biggest_waster(aud)

    if biggest_waster_combo is not None:
        name = f'{biggest_waster_combo["creative"]} x {biggest_waster_combo["audience"]}'
        actions.append(
            f'Ưu tiên cắt hoặc giảm mạnh "{name}" trước vì đây là combination đang lãng phí ngân sách rõ nhất.'
        )
    elif biggest_waster_creative is not None:
        name = str(biggest_waster_creative["creative"])
        actions.append(
            f'Ưu tiên xử lý creative "{name}" trước vì đang tiêu nhiều ngân sách nhưng hiệu quả chưa đủ tốt.'
        )
    elif biggest_waster_audience is not None:
        name = str(biggest_waster_audience["audience"])
        actions.append(
            f'Ưu tiên xử lý audience "{name}" trước vì đang kéo giảm efficiency khá rõ.'
        )

    if best_scale_combo is not None:
        name = f'{best_scale_combo["creative"]} x {best_scale_combo["audience"]}'
        actions.append(
            f'Nếu cần tăng volume, nên ưu tiên scale "{name}" trước vì đây là nhóm tốt nhất ở cấp combination.'
        )
    elif best_scale_creative is not None:
        name = str(best_scale_creative["creative"])
        actions.append(
            f'Ở tầng creative, "{name}" là ứng viên scale tốt nhất hiện tại.'
        )
    elif best_scale_audience is not None:
        name = str(best_scale_audience["audience"])
        actions.append(
            f'Ở tầng audience, "{name}" là nhóm đáng tăng ngân sách nhất hiện tại.'
        )

    return actions[:3]


# =========================================================
# CROSS TABLE PATTERN
# =========================================================
def get_metric_from_ff(ff, metric_name, column_name):
    row = ff[ff["Metric"] == metric_name]
    if row.empty:
        return np.nan
    return row[column_name].values[0]

def get_top_row_by_suggest(df, suggest_label):
    if df is None or df.empty or "Suggest" not in df.columns:
        return None
    tmp = df[df["Suggest"] == suggest_label].copy()
    if tmp.empty:
        return None

    if "Priority Score" in tmp.columns:
        return tmp.sort_values(["Priority Score", "lead"], ascending=[False, False], na_position="last").iloc[0]

    sort_cols = []
    ascending = []
    if "lead" in tmp.columns:
        sort_cols.append("lead")
        ascending.append(False)
    if "CPL" in tmp.columns:
        sort_cols.append("CPL")
        ascending.append(True)

    if sort_cols:
        return tmp.sort_values(sort_cols, ascending=ascending, na_position="last").iloc[0]
    return tmp.iloc[0]

def get_top_keep_or_test(df):
    if df is None or df.empty or "Suggest" not in df.columns:
        return None
    tmp = df[df["Suggest"].isin(["Keep", "Test Angle/Pillar"])].copy()
    if tmp.empty:
        return None

    if "Priority Score" in tmp.columns:
        return tmp.sort_values(["Priority Score", "lead"], ascending=[False, False], na_position="last").iloc[0]

    sort_cols = []
    ascending = []
    if "lead" in tmp.columns:
        sort_cols.append("lead")
        ascending.append(False)
    if "spend" in tmp.columns:
        sort_cols.append("spend")
        ascending.append(False)

    if sort_cols:
        return tmp.sort_values(sort_cols, ascending=ascending, na_position="last").iloc[0]
    return tmp.iloc[0]

def get_top_turn_off(df):
    if df is None or df.empty or "Suggest" not in df.columns:
        return None
    tmp = df[df["Suggest"] == "Turn Off"].copy()
    if tmp.empty:
        return None

    if "Priority Score" in tmp.columns:
        return tmp.sort_values(["Priority Score", "spend"], ascending=[False, False], na_position="last").iloc[0]

    sort_cols = []
    ascending = []
    if "spend" in tmp.columns:
        sort_cols.append("spend")
        ascending.append(False)
    if "CPL" in tmp.columns:
        sort_cols.append("CPL")
        ascending.append(False)

    if sort_cols:
        return tmp.sort_values(sort_cols, ascending=ascending, na_position="last").iloc[0]
    return tmp.iloc[0]

def get_cross_table_patterns(cr=None, aud=None, ca=None, tl=None, plan_cpl=np.nan):
    patterns = []

    scale_creative = get_top_row_by_suggest(cr, "Scale")
    scale_audience = get_top_row_by_suggest(aud, "Scale")
    scale_ca = get_top_row_by_suggest(ca, "Scale")

    if scale_creative is not None and scale_audience is not None and scale_ca is not None:
        patterns.append(
            "Ở cả 3 góc nhìn creative, audience và combination đều đã xuất hiện nhóm có thể scale. Điều này cho thấy vẫn còn room để đẩy volume, nhưng nên ưu tiên scale từ combination tốt trước để giảm rủi ro."
        )

    keep_creative = get_top_keep_or_test(cr)
    keep_audience = get_top_keep_or_test(aud)

    if keep_creative is not None and keep_audience is not None:
        creative_name = str(keep_creative["creative"])
        audience_name = str(keep_audience["audience"])
        patterns.append(
            f'Ở tầng giữa funnel, "{creative_name}" và "{audience_name}" đang nằm trong nhóm giữ/test. Đây là tín hiệu nên tối ưu sâu hơn về message-match giữa creative và audience trước khi scale rộng.'
        )

    if ca is not None and not ca.empty and "Suggest" in ca.columns:
        worst_combo = get_top_turn_off(ca)
        if worst_combo is not None:
            combo_name = f'{worst_combo["creative"]} x {worst_combo["audience"]}'
            patterns.append(
                f'Combination "{combo_name}" đang là điểm yếu rõ hơn ở mức ghép cặp. Điều này cho thấy không phải creative nào cũng hợp với mọi audience, nên tránh scale đại trà theo từng lớp riêng lẻ.'
            )

    if tl is not None and not tl.empty:
        lead_status = get_trend_status(tl["lead"], higher_is_better=True)
        cpl_status = get_trend_status(tl["CPL"], higher_is_better=False)

        if lead_status == "improving" and cpl_status == "declining":
            patterns.append(
                "Lead đang tăng nhưng CPL cũng đang xấu đi. Đây là pattern scale có volume nhưng efficiency bắt đầu yếu, nên tăng ngân sách chậm hơn và ưu tiên nhóm có CPL tốt thật sự."
            )
        elif lead_status == "declining" and cpl_status == "declining":
            patterns.append(
                "Cả lead lẫn CPL đều đang xấu đi ở giai đoạn gần đây. Đây là dấu hiệu cần rà lại cả targeting, creative và pacing ngân sách."
            )
        elif lead_status == "improving" and cpl_status == "improving":
            patterns.append(
                "Lead tăng đồng thời CPL cải thiện là tín hiệu rất tốt. Nếu cost còn trong vùng kiểm soát, có thể cân nhắc scale có chọn lọc."
            )

    if ca is not None and not ca.empty and pd.notna(plan_cpl) and plan_cpl > 0:
        zero_lead_high_spend = ca[
            (pd.to_numeric(ca["lead"], errors="coerce").fillna(0) <= 0)
            & (pd.to_numeric(ca["spend"], errors="coerce").fillna(0) >= plan_cpl * 1.5)
        ].copy()

        if not zero_lead_high_spend.empty:
            patterns.append(
                "Có combination đã spend vượt ngưỡng 1.5x CPL plan nhưng chưa ra lead. Đây là vùng lãng phí rõ ràng, nên ưu tiên tắt sớm để giải phóng ngân sách."
            )

    return patterns[:5]


# =========================================================
# LOCAL COPILOT INSIGHT
# =========================================================
def build_local_executive_insight(ff, breakdown_show, tl, cr=None, aud=None, ca=None):
    lines = []

    cost_achv = get_metric_from_ff(ff, "Cost", "Achievement")
    lead_achv = get_metric_from_ff(ff, "Lead", "Achievement")
    cpl_achv = get_metric_from_ff(ff, "CPL", "Achievement")
    plan_cpl = get_metric_from_ff(ff, "CPL", "Planning")

    lines.append("## AI Executive Summary")
    lines.append("")
    lines.append("## Tổng quan hiệu suất")

    if pd.notna(lead_achv) and pd.notna(cpl_achv):
        if lead_achv >= 1 and cpl_achv <= 1:
            lines.append("- Performance overall đang rất tốt: vừa đạt volume lead, vừa giữ được efficiency.")
        elif lead_achv >= 1:
            lines.append("- Volume lead đã đạt plan nhưng efficiency đang có dấu hiệu kém hơn, cần kiểm soát CPL khi scale.")
        elif cpl_achv <= 1:
            lines.append("- Efficiency đang tốt nhưng volume chưa đạt. Đây là cơ hội để scale thêm ở nhóm hiệu quả.")
        else:
            lines.append("- Cả volume và efficiency đều chưa đạt kỳ vọng, cần rà soát lại toàn bộ funnel.")

    if pd.notna(cost_achv):
        if cost_achv < 0.8:
            lines.append("- Cost đang thấp hơn plan khá nhiều. Nếu performance ổn, vẫn còn room để tăng ngân sách.")
        elif cost_achv <= 1:
            lines.append("- Cost đang nằm trong vùng kiểm soát so với plan tổng.")
        else:
            lines.append("- Cost đã vượt plan, cần theo dõi chặt xem volume có tăng tương xứng hay không.")

    lines.append("")
    lines.append("## Driver chính đang kéo hiệu suất")
    lines.append(f"- {get_main_driver_summary(ff, tl)}")

    if not tl.empty:
        lead_status = get_trend_status(tl["lead"], higher_is_better=True)
        cpl_status = get_trend_status(tl["CPL"], higher_is_better=False)
        cr_status = get_trend_status(tl["CR"], higher_is_better=True)

        if lead_status == "declining" and cr_status == "declining":
            lines.append("- Lead giảm gần đây đi cùng với CR giảm, nên nguyên nhân có vẻ nằm ở chất lượng chuyển đổi chứ không chỉ ở volume traffic.")
        elif lead_status == "declining" and cr_status != "declining":
            lines.append("- Lead giảm nhưng CR chưa xấu đi rõ, nên nên kiểm tra xem lượng click hoặc phân bổ ngân sách có đang giảm hay không.")
        elif lead_status == "improving" and cpl_status == "declining":
            lines.append("- Volume đang tăng nhưng efficiency không đi cùng. Đây là dạng tăng trưởng cần kiểm soát chặt về pacing.")

    lines.append("")
    lines.append("## Góc nhìn theo breakdown")

    if breakdown_show is not None and not breakdown_show.empty:
        best_result = breakdown_show.dropna(subset=["Achv Result"])
        best_eff = breakdown_show.dropna(subset=["Achv CP_Result"])
        weak_result = breakdown_show.dropna(subset=["Achv Result"])

        if not best_result.empty:
            row = best_result.sort_values("Achv Result", ascending=False).iloc[0]
            lines.append(
                f'- Nhóm "{row["Channel"]} - {row["Objective"]}" đang dẫn đầu về result với achievement = {fmt_pct(row["Achv Result"])}.'
            )

        if not best_eff.empty:
            row = best_eff.sort_values("Achv CP_Result", ascending=True).iloc[0]
            lines.append(
                f'- Nhóm "{row["Channel"]} - {row["Objective"]}" đang hiệu quả nhất về CP_Result so với plan ({fmt_pct(row["Achv CP_Result"])}).'
            )

        if not weak_result.empty:
            row = weak_result.sort_values("Achv Result", ascending=True).iloc[0]
            lines.append(
                f'- Nhóm "{row["Channel"]} - {row["Objective"]}" đang kéo yếu result tổng hơn các nhóm còn lại và nên được rà soát trước.'
            )

    lines.append("")
    lines.append("## Nhóm đóng góp lớn / đáng chú ý")

    best_scale_cr = get_best_scaler(cr)
    best_scale_aud = get_best_scaler(aud)
    best_scale_ca = get_best_scaler(ca)

    biggest_waster_cr = get_biggest_waster(cr)
    biggest_waster_aud = get_biggest_waster(aud)
    biggest_waster_ca = get_biggest_waster(ca)

    if best_scale_ca is not None:
        name = f'{best_scale_ca["creative"]} x {best_scale_ca["audience"]}'
        lines.append(
            f'- "{name}" là nhóm scale đáng chú ý nhất hiện tại vì vừa tạo lead tốt vừa còn room để tăng ngân sách.'
        )
        lines.append(f'- {get_entity_contribution_text(best_scale_ca, ["creative", "audience"])}')

    elif best_scale_cr is not None:
        name = str(best_scale_cr["creative"])
        lines.append(
            f'- Creative "{name}" đang là ứng viên scale tốt nhất trong account.'
        )
        lines.append(f'- {get_entity_contribution_text(best_scale_cr, ["creative"])}')

    elif best_scale_aud is not None:
        name = str(best_scale_aud["audience"])
        lines.append(
            f'- Audience "{name}" đang là nhóm scale tốt nhất hiện tại.'
        )
        lines.append(f'- {get_entity_contribution_text(best_scale_aud, ["audience"])}')

    if biggest_waster_ca is not None:
        name = f'{biggest_waster_ca["creative"]} x {biggest_waster_ca["audience"]}'
        lines.append(
            f'- "{name}" là vùng lãng phí lớn nhất hiện tại vì đang tiêu spend đáng kể nhưng chưa tạo output tương xứng.'
        )
        lines.append(f'- {get_entity_contribution_text(biggest_waster_ca, ["creative", "audience"])}')
    elif biggest_waster_cr is not None:
        name = str(biggest_waster_cr["creative"])
        lines.append(
            f'- Creative "{name}" là điểm cần xử lý trước vì đang kéo efficiency chung đi xuống.'
        )
        lines.append(f'- {get_entity_contribution_text(biggest_waster_cr, ["creative"])}')
    elif biggest_waster_aud is not None:
        name = str(biggest_waster_aud["audience"])
        lines.append(
            f'- Audience "{name}" là điểm cần xử lý trước ở tầng target.'
        )
        lines.append(f'- {get_entity_contribution_text(biggest_waster_aud, ["audience"])}')

    lines.append("")
    lines.append("## Hành động ưu tiên")

    priority_actions = get_priority_actions(ff, cr=cr, aud=aud, ca=ca)
    if priority_actions:
        for action in priority_actions:
            lines.append(f"- {action}")
    else:
        lines.append("- Hiện chưa có action nào nổi bật vượt trội; nên tiếp tục theo dõi thêm dữ liệu trước khi thay đổi mạnh.")

    lines.append("")
    lines.append("## Pattern chéo giữa các bảng")

    cross_patterns = get_cross_table_patterns(
        cr=cr,
        aud=aud,
        ca=ca,
        tl=tl,
        plan_cpl=plan_cpl,
    )
    if cross_patterns:
        lines.extend([f"- {x}" for x in cross_patterns[:4]])
    else:
        lines.append("- Chưa có pattern chéo quá rõ giữa creative, audience và timeline.")

    lines.append("")
    lines.append("## Cảnh báo / Risk cần theo dõi")

    risk_bullets = []
    if not tl.empty:
        if detect_volatility(tl["lead"]):
            risk_bullets.append("- Lead đang biến động mạnh giữa các ngày, nên cẩn trọng khi kết luận quá sớm.")
        if detect_volatility(tl["CPL"]):
            risk_bullets.append("- CPL dao động khá lớn, có thể có rủi ro creative fatigue hoặc phân bổ budget chưa ổn.")
        lead_status = get_trend_status(tl["lead"], higher_is_better=True)
        cpl_status = get_trend_status(tl["CPL"], higher_is_better=False)
        if lead_status == "declining":
            risk_bullets.append("- Lead đang có xu hướng giảm dần ở giai đoạn gần đây.")
        if cpl_status == "declining":
            risk_bullets.append("- CPL đang xấu đi gần đây, cần kiểm tra xem việc scale có đang làm giảm efficiency hay không.")

    if ca is not None and not ca.empty and pd.notna(plan_cpl) and plan_cpl > 0:
        zero_lead_high_spend = ca[
            (pd.to_numeric(ca["lead"], errors="coerce").fillna(0) <= 0)
            & (pd.to_numeric(ca["spend"], errors="coerce").fillna(0) >= plan_cpl * 1.5)
        ]
        if not zero_lead_high_spend.empty:
            risk_bullets.append("- Có combination đã spend vượt ngưỡng an toàn nhưng chưa tạo lead. Đây là rủi ro lãng phí cần ưu tiên xử lý.")

    if not risk_bullets:
        risk_bullets.append("- Chưa thấy cảnh báo quá lớn ở mức tổng thể, nhưng vẫn nên theo dõi sát trend CPL và lead theo ngày.")

    lines.extend(risk_bullets[:4])
    return "\n".join(lines)

def build_local_entity_insight(entity_name, entity_df, name_columns, raw_df=None):
    if entity_df is None or entity_df.empty:
        return f"## {entity_name}\n- Không có dữ liệu để phân tích."

    lines = [f"## {entity_name}"]

    scale_df = entity_df[entity_df["Suggest"] == "Scale"].copy() if "Suggest" in entity_df.columns else pd.DataFrame()
    keep_df = entity_df[entity_df["Suggest"].isin(["Keep", "Test Angle/Pillar"])].copy() if "Suggest" in entity_df.columns else pd.DataFrame()
    off_df = entity_df[entity_df["Suggest"] == "Turn Off"].copy() if "Suggest" in entity_df.columns else pd.DataFrame()

    lines.append("")
    lines.append("### Nhóm nên Scale")
    if not scale_df.empty:
        top = get_best_scaler(scale_df)
        name = " x ".join([str(top[c]) for c in name_columns])
        trend_phrase = get_entity_trend_phrase(raw_df, name_columns, top) if raw_df is not None else "chưa có trend phrase"
        lines.append(
            f'- "{name}" đang là nhóm scale tốt vì tạo ra {fmt(top["lead"])} lead với CPL = {fmt(top["CPL"])}. Đồng thời {trend_phrase}.'
        )
        if "Spend Share" in top.index and "Lead Share" in top.index:
            lines.append(
                f'- Nhóm này hiện chiếm {fmt_pct(top["Spend Share"])} spend và đóng góp {fmt_pct(top["Lead Share"])} lead.'
            )
    else:
        lines.append("- Chưa có nhóm scale nổi bật.")

    lines.append("")
    lines.append("### Nhóm nên Giữ / Test thêm")
    if not keep_df.empty:
        top = get_priority_entity(keep_df, ["Keep", "Test Angle/Pillar"])
        name = " x ".join([str(top[c]) for c in name_columns])
        trend_phrase = get_entity_trend_phrase(raw_df, name_columns, top) if raw_df is not None else "chưa có trend phrase"
        lines.append(
            f'- "{name}" nên được giữ/test thêm vì đã có tín hiệu volume hoặc scale nhất định nhưng efficiency chưa đủ đẹp để scale mạnh. Hiện {trend_phrase}.'
        )
    else:
        lines.append("- Chưa có nhóm keep/test nổi bật.")

    lines.append("")
    lines.append("### Nhóm nên Tắt")
    if not off_df.empty:
        top = get_biggest_waster(off_df)
        name = " x ".join([str(top[c]) for c in name_columns])
        trend_phrase = get_entity_trend_phrase(raw_df, name_columns, top) if raw_df is not None else "chưa có trend phrase"
        lines.append(
            f'- "{name}" nên tắt hoặc giảm mạnh vì spend đã lên tới {fmt(top["spend"])} nhưng hiệu quả chưa đủ tốt để giữ ngân sách. Gần đây {trend_phrase}.'
        )
        if "Spend Share" in top.index and "Lead Share" in top.index:
            lines.append(
                f'- Nhóm này đang chiếm {fmt_pct(top["Spend Share"])} spend nhưng chỉ đóng góp {fmt_pct(top["Lead Share"])} lead.'
            )
    else:
        lines.append("- Chưa có nhóm cần tắt rõ ràng.")

    return "\n".join(lines)


# =========================================================
# EXPORT
# =========================================================
def export_to_excel(dataframes):
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
        workbook = writer.book

        header_fmt = workbook.add_format(
            {
                "bold": True,
                "bg_color": "#DCEBFF",
                "border": 1,
                "align": "center",
                "valign": "vcenter",
            }
        )
        normal_fmt = workbook.add_format({"border": 1})
        percent_fmt = workbook.add_format({"num_format": "0.00%", "border": 1})
        number_fmt = workbook.add_format({"num_format": "#,##0", "border": 1})

        for sheet_name, df in dataframes.items():
            if df is None or df.empty:
                continue

            clean_sheet_name = sheet_name[:31]
            export_df = df.copy()
            export_df.to_excel(writer, sheet_name=clean_sheet_name, index=False)

            worksheet = writer.sheets[clean_sheet_name]

            for col_num, value in enumerate(export_df.columns.values):
                worksheet.write(0, col_num, value, header_fmt)

            for i, col in enumerate(export_df.columns):
                max_len = max(
                    len(str(col)),
                    export_df[col].astype(str).map(len).max() if not export_df.empty else 0,
                ) + 2
                worksheet.set_column(i, i, min(max_len, 32))

            for row_num in range(1, len(export_df) + 1):
                for col_num, col_name in enumerate(export_df.columns):
                    value = export_df.iloc[row_num - 1][col_name]
                    fmt_to_use = normal_fmt

                    if "Achv" in str(col_name) or col_name in ["CTR", "CR", "Achievement", "Spend Share", "Lead Share"]:
                        if pd.notna(value) and isinstance(value, (int, float, np.floating)):
                            fmt_to_use = percent_fmt
                    elif isinstance(value, (int, float, np.floating)) and col_name not in ["Suggest", "Why"]:
                        fmt_to_use = number_fmt

                    worksheet.write(row_num, col_num, value, fmt_to_use)

            worksheet.freeze_panes(1, 0)

    output.seek(0)
    return output


# =========================================================
# SESSION STATE
# =========================================================
for key in [
    "local_exec_text",
    "local_creative_text",
    "local_audience_text",
    "local_ca_text",
]:
    if key not in st.session_state:
        st.session_state[key] = ""

if "analysis_signature" not in st.session_state:
    st.session_state["analysis_signature"] = None

if "insight_reset_notice" not in st.session_state:
    st.session_state["insight_reset_notice"] = False


# =========================================================
# APP TITLE
# =========================================================
st.markdown(
    """
<div class="app-title-wrap">
    <div class="app-title-main">📊 AI Marketing Copilot v3.2.1</div>
    <div class="app-title-sub">
        100% local Streamlit copilot for marketer: raw ads data → KPI → trend → recommendation → executive insight.
    </div>
</div>
""",
    unsafe_allow_html=True,
)


# =========================================================
# SIDEBAR
# =========================================================
st.sidebar.header("Planning Input")
plan_cost = st.sidebar.number_input("Planning Cost", value=450000000.0)
plan_impression = st.sidebar.number_input("Planning Impression", value=6000000.0)
plan_click = st.sidebar.number_input("Planning Click", value=10000.0)
plan_lead = st.sidebar.number_input("Planning Lead", value=1500.0)
plan_cpl = st.sidebar.number_input("Planning CPL", value=250000.0)

st.sidebar.markdown("---")
st.sidebar.caption("Upload raw ads data (.csv / .xlsx / .xls)")
file = st.file_uploader("Upload file", type=["csv", "xlsx", "xls"])


# =========================================================
# MAIN APP
# =========================================================
if file:
    try:
        df = read_uploaded_file(file)
        df.columns = [str(c).strip().lower() for c in df.columns]

        if not validate_columns(df):
            st.stop()

        for col in ["spend", "impression", "click", "results"]:
            df[col] = pd.to_numeric(df[col], errors="coerce")

        for col in ["channel", "objective", "creative"]:
            df[col] = df[col].apply(normalize_text)

        if "audience" in df.columns:
            df["audience"] = df["audience"].apply(normalize_text)

        df["date"] = pd.to_datetime(df["date"], errors="coerce")

        df["lead"] = np.where(
            df["objective"].astype(str).str.lower().str.contains("lead", na=False),
            df["results"],
            0,
        )

        df["ctr"] = safe_div(df["click"], df["impression"])
        df["cr"] = safe_div(df["lead"], df["click"])
        df["cpl"] = safe_div(df["spend"], df["lead"])

        # =========================
        # BREAKDOWN PLANNING
        # =========================
        st.sidebar.markdown("---")
        st.sidebar.header("Breakdown Planning")

        breakdown_keys = (
            df[["channel", "objective"]]
            .drop_duplicates()
            .sort_values(["channel", "objective"])
            .itertuples(index=False, name=None)
        )

        BREAKDOWN_PLAN = {}

        for channel_name, objective_name in breakdown_keys:
            default_plan = DEFAULT_BREAKDOWN_PLAN.get(
                (channel_name, objective_name),
                {
                    "plan_cost": 0.0,
                    "plan_result": 0.0,
                    "plan_cp_result": 0.0,
                },
            )

            st.sidebar.subheader(f"{channel_name} - {objective_name}")

            safe_channel = str(channel_name).lower().replace(" ", "_").replace("-", "_")
            safe_objective = str(objective_name).lower().replace(" ", "_").replace("-", "_")

            plan_cost_input = st.sidebar.number_input(
                f"{channel_name} - {objective_name} Plan Cost",
                value=float(default_plan["plan_cost"]),
                key=f"plan_cost_{safe_channel}_{safe_objective}",
            )

            plan_result_input = st.sidebar.number_input(
                f"{channel_name} - {objective_name} Plan Result",
                value=float(default_plan["plan_result"]),
                key=f"plan_result_{safe_channel}_{safe_objective}",
            )

            plan_cp_result_input = st.sidebar.number_input(
                f"{channel_name} - {objective_name} Plan CP_Result",
                value=float(default_plan["plan_cp_result"]),
                key=f"plan_cp_result_{safe_channel}_{safe_objective}",
            )

            BREAKDOWN_PLAN[(channel_name, objective_name)] = {
                "plan_cost": plan_cost_input,
                "plan_result": plan_result_input,
                "plan_cp_result": plan_cp_result_input,
            }

        # =========================
        # FILTERS
        # =========================
        st.markdown('<div class="filter-card">', unsafe_allow_html=True)
        st.markdown("### Filters")
        f1, f2, f3, f4 = st.columns(4)

        objective_options = sorted([x for x in df["objective"].dropna().unique().tolist() if x != ""])
        selected_objectives = f1.multiselect("Objective", options=objective_options, default=objective_options)

        channel_options = sorted([x for x in df["channel"].dropna().unique().tolist() if x != ""])
        selected_channels = f2.multiselect("Channel", options=channel_options, default=channel_options)

        min_date = df["date"].dropna().min()
        max_date = df["date"].dropna().max()

        if pd.notna(min_date) and pd.notna(max_date):
            start_date = f3.date_input("Start Date", value=min_date.date())
            end_date = f4.date_input("End Date", value=max_date.date())
        else:
            start_date = None
            end_date = None
            f3.info("No valid date")
            f4.info("No valid date")

        st.markdown("</div>", unsafe_allow_html=True)

        filtered_df = df.copy()

        if selected_objectives:
            filtered_df = filtered_df[filtered_df["objective"].isin(selected_objectives)]
        else:
            st.warning("Vui lòng chọn ít nhất 1 objective.")
            st.stop()

        if selected_channels:
            filtered_df = filtered_df[filtered_df["channel"].isin(selected_channels)]
        else:
            st.warning("Vui lòng chọn ít nhất 1 channel.")
            st.stop()

        if start_date is not None and end_date is not None:
            filtered_df = filtered_df[
                (filtered_df["date"].dt.date >= start_date)
                & (filtered_df["date"].dt.date <= end_date)
            ]

        if filtered_df.empty:
            st.warning("Không có dữ liệu sau khi filter.")
            st.stop()

        # =========================
        # RESET INSIGHT IF CONTEXT CHANGED
        # =========================
        current_signature = build_analysis_signature(
            file_name=file.name,
            selected_objectives=selected_objectives,
            selected_channels=selected_channels,
            start_date=start_date,
            end_date=end_date,
            plan_cost=plan_cost,
            plan_impression=plan_impression,
            plan_click=plan_click,
            plan_lead=plan_lead,
            plan_cpl=plan_cpl,
            breakdown_plan=BREAKDOWN_PLAN,
        )

        if st.session_state["analysis_signature"] is None:
            st.session_state["analysis_signature"] = current_signature
        elif st.session_state["analysis_signature"] != current_signature:
            reset_local_insights()
            st.session_state["analysis_signature"] = current_signature
            st.session_state["insight_reset_notice"] = True

        if st.session_state.get("insight_reset_notice", False):
            st.info("Insight cũ đã được reset vì dữ liệu, filter hoặc planning input đã thay đổi. Hãy bấm Generate lại.")
            st.session_state["insight_reset_notice"] = False

        main_perf_df = get_main_objective_df(filtered_df)

        ff_plan = build_full_funnel_plan_context(
            selected_objectives=selected_objectives,
            objective_options=objective_options,
            filtered_df=filtered_df,
            breakdown_plan=BREAKDOWN_PLAN,
            plan_cost=plan_cost,
            plan_impression=plan_impression,
            plan_click=plan_click,
            plan_lead=plan_lead,
            plan_cpl=plan_cpl,
        )

        # =========================
        # TOP METRICS
        # =========================
        total_cost = filtered_df["spend"].sum()
        total_lead = filtered_df["lead"].sum()
        total_impression = filtered_df["impression"].sum()
        total_click = filtered_df["click"].sum()
        total_ctr = safe_div_scalar(total_click, total_impression)
        total_cr = safe_div_scalar(total_lead, total_click)
        total_cpl = safe_div_scalar(total_cost, total_lead)
        cost_achv = safe_div_scalar(total_cost, ff_plan["cost"])

        k1, k2, k3, k4, k5, k6 = st.columns(6)
        k1.markdown(metric_card("Cost", fmt(total_cost), "Tổng spend sau filter"), unsafe_allow_html=True)
        k2.markdown(metric_card("Lead", fmt(total_lead), "Lead theo logic objective chứa 'lead'"), unsafe_allow_html=True)
        k3.markdown(metric_card("CPL", fmt(total_cpl), "Cost / Lead"), unsafe_allow_html=True)
        k4.markdown(metric_card("CTR", fmt_pct(total_ctr), "Click / Impression"), unsafe_allow_html=True)
        k5.markdown(metric_card("CR", fmt_pct(total_cr), "Lead / Click"), unsafe_allow_html=True)
        k6.markdown(metric_card("Cost Achv", fmt_pct(cost_achv), "Actual / Plan"), unsafe_allow_html=True)

        # =====================================================
        # 1. FULL FUNNEL
        # =====================================================
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        render_section_header(
            table_no="1",
            title="Full Funnel Metrics",
            subtitle="Overview of planning vs actual performance at funnel level.",
            tags=[("tag-trend", "Funnel Summary")],
        )

        ff = pd.DataFrame(
            {
                "Metric": ["Cost", "Impression", "Click", "Lead", "CPL"],
                "Planning": [
                    ff_plan["cost"],
                    ff_plan["impression"],
                    ff_plan["click"],
                    ff_plan["lead"],
                    ff_plan["cpl"],
                ],
                "Actual": [
                    total_cost,
                    filtered_df["impression"].sum(),
                    filtered_df["click"].sum(),
                    total_lead,
                    total_cpl,
                ],
            }
        )
        ff["Achievement"] = safe_div(ff["Actual"], ff["Planning"])

        def style_ff(source_df):
            s = pd.DataFrame("", index=source_df.index, columns=source_df.columns)
            for i in source_df.index:
                metric = source_df.loc[i, "Metric"]
                achv_value = source_df.loc[i, "Achievement"]
                if metric in ["Cost", "CPL"]:
                    s.loc[i, "Achievement"] = achv_color_low_good(achv_value)
                else:
                    s.loc[i, "Achievement"] = achv_color_high_good(achv_value)
            return s

        ff_display = ff.copy()
        ff_display["Planning"] = ff_display["Planning"].apply(fmt)
        ff_display["Actual"] = ff_display["Actual"].apply(fmt)
        ff_display["Achievement"] = ff_display["Achievement"].apply(fmt_pct)

        st.markdown('<div class="pretty-table-note">Performance summary table with planning, actual and achievement.</div>', unsafe_allow_html=True)
        st.dataframe(ff_display.style.apply(lambda _: style_ff(ff), axis=None), use_container_width=True)
        render_simple_suggestions("Optimization Suggestion - Full Funnel", generate_full_funnel_suggestions(ff))
        st.markdown("</div>", unsafe_allow_html=True)

        # =====================================================
        # 2. BREAKDOWN BY CHANNEL X OBJECTIVE
        # =====================================================
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        render_section_header(
            table_no="2",
            title="Breakdown by Channel x Objective",
            subtitle="Business view by planning, actual and achievement.",
            tags=[("tag-plan", "Planning"), ("tag-actual", "Actual"), ("tag-achv", "Achievement")],
        )

        temp = filtered_df.copy()
        temp["actual_result"] = np.where(
            temp["objective"].str.lower().str.contains("lead", na=False),
            temp["lead"],
            temp["impression"],
        )

        breakdown = (
            temp.groupby(["channel", "objective"], dropna=False)
            .agg({"spend": "sum", "actual_result": "sum"})
            .reset_index()
        )

        breakdown["actual_cp_result"] = safe_div(breakdown["spend"], breakdown["actual_result"])
        breakdown["plan_cost"] = np.nan
        breakdown["plan_result"] = np.nan
        breakdown["plan_cp_result"] = np.nan

        for i in breakdown.index:
            key = (breakdown.loc[i, "channel"], breakdown.loc[i, "objective"])
            if key in BREAKDOWN_PLAN:
                breakdown.loc[i, "plan_cost"] = BREAKDOWN_PLAN[key]["plan_cost"]
                breakdown.loc[i, "plan_result"] = BREAKDOWN_PLAN[key]["plan_result"]
                breakdown.loc[i, "plan_cp_result"] = BREAKDOWN_PLAN[key]["plan_cp_result"]

        breakdown["Achv Cost"] = safe_div(breakdown["spend"], breakdown["plan_cost"])
        breakdown["Achv Result"] = safe_div(breakdown["actual_result"], breakdown["plan_result"])
        breakdown["Achv CP_Result"] = safe_div(breakdown["actual_cp_result"], breakdown["plan_cp_result"])

        breakdown_show = pd.DataFrame(
            {
                "Channel": breakdown["channel"],
                "Objective": breakdown["objective"],
                "Plan Cost": breakdown["plan_cost"],
                "Plan Result": breakdown["plan_result"],
                "Plan CP_Result": breakdown["plan_cp_result"],
                "Actual Cost": breakdown["spend"],
                "Actual Result": breakdown["actual_result"],
                "Actual CP_Result": breakdown["actual_cp_result"],
                "Achv Cost": breakdown["Achv Cost"],
                "Achv Result": breakdown["Achv Result"],
                "Achv CP_Result": breakdown["Achv CP_Result"],
            }
        )

        render_breakdown_html_table(breakdown_show)
        render_simple_suggestions("Optimization Suggestion - Channel x Objective", generate_breakdown_suggestions(breakdown_show))
        st.markdown("</div>", unsafe_allow_html=True)

        # =====================================================
        # 3. TIMELINE
        # =====================================================
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        render_section_header(
            table_no="3",
            title="Breakdown by Timeline",
            subtitle="Daily trend view for cost, lead, CR and CPL.",
            tags=[("tag-trend", "Trend Insight")],
        )

        tl = (
            filtered_df.groupby("date", dropna=False)
            .agg(
                {
                    "spend": "sum",
                    "lead": "sum",
                    "impression": "sum",
                    "click": "sum",
                }
            )
            .reset_index()
        )

        tl = tl.dropna(subset=["date"]).sort_values("date")
        tl["CPL"] = safe_div(tl["spend"], tl["lead"])
        tl["CTR"] = safe_div(tl["click"], tl["impression"])
        tl["CR"] = safe_div(tl["lead"], tl["click"])
        tl["date_str"] = tl["date"].dt.strftime("%m/%d/%Y")

        if not tl.empty:
            chart_tab1, chart_tab2, chart_tab3, chart_tab4 = st.tabs(["Lead", "CPL", "Cost", "CR"])
            with chart_tab1:
                st.line_chart(tl.set_index("date_str")[["lead"]], use_container_width=True)
            with chart_tab2:
                cpl_chart_df = tl[["date_str", "CPL"]].dropna()
                if cpl_chart_df.empty:
                    st.info("Không đủ dữ liệu để vẽ CPL.")
                else:
                    st.line_chart(cpl_chart_df.set_index("date_str")[["CPL"]], use_container_width=True)
            with chart_tab3:
                st.line_chart(tl.set_index("date_str")[["spend"]], use_container_width=True)
            with chart_tab4:
                cr_chart_df = tl[["date_str", "CR"]].dropna()
                if cr_chart_df.empty:
                    st.info("Không đủ dữ liệu để vẽ CR.")
                else:
                    st.line_chart(cr_chart_df.set_index("date_str")[["CR"]], use_container_width=True)

        render_trend_insight("Trend Insight", generate_trend_insights(tl))

        tl_cost_q1, tl_cost_q2 = get_quantiles(tl["spend"])
        tl_lead_q1, tl_lead_q2 = get_quantiles(tl["lead"])
        tl_cr_q1, tl_cr_q2 = get_quantiles(tl["CR"])

        tl_show = tl[["date_str", "spend", "lead", "impression", "click", "CTR", "CR", "CPL"]].copy()
        tl_show.columns = ["Date", "Cost", "Lead", "Impression", "Click", "CTR", "CR", "CPL"]

        def style_timeline(source_df):
            s = pd.DataFrame("", index=source_df.index, columns=source_df.columns)
            for i in source_df.index:
                s.loc[i, "Cost"] = style_cost_3color(source_df.loc[i, "Cost"], tl_cost_q1, tl_cost_q2)
                s.loc[i, "Lead"] = style_high_good_3color(source_df.loc[i, "Lead"], tl_lead_q1, tl_lead_q2)
                s.loc[i, "CR"] = style_high_good_3color(source_df.loc[i, "CR"], tl_cr_q1, tl_cr_q2)
                s.loc[i, "CPL"] = style_cpl_vs_plan(source_df.loc[i, "CPL"], plan_cpl)
            return s

        tl_display = tl_show.copy()
        for col in ["Cost", "Lead", "Impression", "Click", "CPL"]:
            tl_display[col] = tl_display[col].apply(fmt)
        for col in ["CTR", "CR"]:
            tl_display[col] = tl_display[col].apply(fmt_pct)

        st.markdown('<div class="pretty-table-note">Timeline table with daily heatmap for cost, lead, CR and CPL.</div>', unsafe_allow_html=True)
        st.dataframe(tl_display.style.apply(lambda _: style_timeline(tl_show), axis=None), use_container_width=True)
        render_simple_suggestions("Optimization Suggestion - Timeline", generate_timeline_suggestions(tl))
        st.markdown("</div>", unsafe_allow_html=True)

        # =====================================================
        # 4. CREATIVE ANALYSIS
        # =====================================================
        cr = None
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        render_section_header(
            table_no="4",
            title="Creative Analysis",
            subtitle="Evaluate creative by cost, lead, CR, CPL and action suggestion. Reach objective is excluded.",
            tags=[("tag-entity", "Main Objective Only")],
        )

        if main_perf_df.empty:
            st.info("Sau khi loại objective Reach, hiện chưa còn dữ liệu performance chính cho Creative Analysis.")
        else:
            cr = (
                main_perf_df.groupby("creative", dropna=False)
                .agg({"spend": "sum", "click": "sum", "impression": "sum", "lead": "sum"})
                .reset_index()
            )

            cr["CR"] = safe_div(cr["lead"], cr["click"])
            cr["CPL"] = safe_div(cr["spend"], cr["lead"])

            cr_cost_q1, cr_cost_q2 = get_quantiles(cr["spend"])
            cr_lead_q1, cr_lead_q2 = get_quantiles(cr["lead"])
            cr_cr_q1, cr_cr_q2 = get_quantiles(cr["CR"])

            action_result = cr.apply(
                lambda r: decide_action_detail(
                    r["CPL"], plan_cpl, r["spend"], r["lead"],
                    cr_cost_q1, cr_cost_q2, cr_lead_q1, cr_lead_q2
                ),
                axis=1,
            )
            cr["Suggest"] = action_result.apply(lambda x: x[0])
            cr["Why"] = action_result.apply(lambda x: x[1])
            cr = add_entity_impact_metrics(cr, total_cost, total_lead, plan_cpl)

            cr_display = cr.copy()
            show_cols = ["creative", "spend", "click", "impression", "lead", "CR", "CPL", "Suggest", "Why"]
            cr_display = cr_display[show_cols]
            for c in ["spend", "click", "impression", "lead", "CPL"]:
                cr_display[c] = cr_display[c].apply(fmt)
            cr_display["CR"] = cr_display["CR"].apply(fmt_pct)

            st.markdown('<div class="pretty-table-note">Only main performance objectives are included here. Reach is excluded from creative evaluation.</div>', unsafe_allow_html=True)
            st.dataframe(
                cr_display.style.apply(
                    lambda _: build_display_style(
                        cr_display, cr, cr_cost_q1, cr_cost_q2, cr_lead_q1, cr_lead_q2, cr_cr_q1, cr_cr_q2, plan_cpl
                    ),
                    axis=None
                ),
                use_container_width=True
            )
            render_grouped_suggestions(cr, ["creative"])

        st.markdown("</div>", unsafe_allow_html=True)

        # =====================================================
        # 5. AUDIENCE ANALYSIS
        # =====================================================
        aud = None
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        render_section_header(
            table_no="5",
            title="Audience Analysis",
            subtitle="Understand which audience groups are worth scaling, keeping, testing or turning off. Reach objective is excluded.",
            tags=[("tag-entity", "Main Objective Only")],
        )

        if "audience" in main_perf_df.columns and not main_perf_df.empty:
            aud = (
                main_perf_df.groupby("audience", dropna=False)
                .agg({"spend": "sum", "lead": "sum", "impression": "sum", "click": "sum"})
                .reset_index()
            )

            aud["CPL"] = safe_div(aud["spend"], aud["lead"])
            aud["CTR"] = safe_div(aud["click"], aud["impression"])
            aud["CR"] = safe_div(aud["lead"], aud["click"])

            aud_cost_q1, aud_cost_q2 = get_quantiles(aud["spend"])
            aud_lead_q1, aud_lead_q2 = get_quantiles(aud["lead"])
            aud_cr_q1, aud_cr_q2 = get_quantiles(aud["CR"])

            action_result = aud.apply(
                lambda r: decide_action_detail(
                    r["CPL"], plan_cpl, r["spend"], r["lead"],
                    aud_cost_q1, aud_cost_q2, aud_lead_q1, aud_lead_q2
                ),
                axis=1,
            )
            aud["Suggest"] = action_result.apply(lambda x: x[0])
            aud["Why"] = action_result.apply(lambda x: x[1])
            aud = add_entity_impact_metrics(aud, total_cost, total_lead, plan_cpl)

            aud_display = aud.copy()
            show_cols = ["audience", "spend", "lead", "impression", "click", "CTR", "CR", "CPL", "Suggest", "Why"]
            aud_display = aud_display[show_cols]
            for col in ["spend", "lead", "impression", "click", "CPL"]:
                aud_display[col] = aud_display[col].apply(fmt)
            for col in ["CTR", "CR"]:
                aud_display[col] = aud_display[col].apply(fmt_pct)

            st.markdown('<div class="pretty-table-note">Audience evaluation is focused on main objective data only.</div>', unsafe_allow_html=True)
            st.dataframe(
                aud_display.style.apply(
                    lambda _: build_display_style(
                        aud_display, aud, aud_cost_q1, aud_cost_q2, aud_lead_q1, aud_lead_q2, aud_cr_q1, aud_cr_q2, plan_cpl
                    ),
                    axis=None
                ),
                use_container_width=True
            )
            render_grouped_suggestions(aud, ["audience"])
        else:
            st.info("File hiện chưa có cột audience hoặc sau khi loại Reach thì chưa còn dữ liệu phù hợp cho Audience Analysis.")

        st.markdown("</div>", unsafe_allow_html=True)

        # =====================================================
        # 6. CREATIVE X AUDIENCE ANALYSIS
        # =====================================================
        ca = None
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        render_section_header(
            table_no="6",
            title="Creative x Audience Analysis",
            subtitle="Deep dive to find the strongest combinations for optimization. Reach objective is excluded.",
            tags=[("tag-entity", "Main Objective Only")],
        )

        if "audience" in main_perf_df.columns and not main_perf_df.empty:
            ca = (
                main_perf_df.groupby(["creative", "audience"], dropna=False)
                .agg({"spend": "sum", "lead": "sum", "impression": "sum", "click": "sum"})
                .reset_index()
            )

            ca["CPL"] = safe_div(ca["spend"], ca["lead"])
            ca["CTR"] = safe_div(ca["click"], ca["impression"])
            ca["CR"] = safe_div(ca["lead"], ca["click"])

            ca_cost_q1, ca_cost_q2 = get_quantiles(ca["spend"])
            ca_lead_q1, ca_lead_q2 = get_quantiles(ca["lead"])
            ca_cr_q1, ca_cr_q2 = get_quantiles(ca["CR"])

            action_result = ca.apply(
                lambda r: decide_action_detail(
                    r["CPL"], plan_cpl, r["spend"], r["lead"],
                    ca_cost_q1, ca_cost_q2, ca_lead_q1, ca_lead_q2
                ),
                axis=1,
            )
            ca["Suggest"] = action_result.apply(lambda x: x[0])
            ca["Why"] = action_result.apply(lambda x: x[1])
            ca = add_entity_impact_metrics(ca, total_cost, total_lead, plan_cpl)

            ca_display = ca.copy()
            show_cols = ["creative", "audience", "spend", "lead", "impression", "click", "CTR", "CR", "CPL", "Suggest", "Why"]
            ca_display = ca_display[show_cols]
            for col in ["spend", "lead", "impression", "click", "CPL"]:
                ca_display[col] = ca_display[col].apply(fmt)
            for col in ["CTR", "CR"]:
                ca_display[col] = ca_display[col].apply(fmt_pct)

            st.markdown('<div class="pretty-table-note">Combination analysis is limited to main performance objectives, excluding reach.</div>', unsafe_allow_html=True)
            st.dataframe(
                ca_display.style.apply(
                    lambda _: build_display_style(
                        ca_display, ca, ca_cost_q1, ca_cost_q2, ca_lead_q1, ca_lead_q2, ca_cr_q1, ca_cr_q2, plan_cpl
                    ),
                    axis=None
                ),
                use_container_width=True
            )
            render_grouped_suggestions(ca, ["creative", "audience"])
        else:
            st.info("File hiện chưa có cột audience hoặc sau khi loại Reach thì chưa còn dữ liệu phù hợp cho Creative x Audience Analysis.")

        st.markdown("</div>", unsafe_allow_html=True)

        # =====================================================
        # 7. LOCAL COPILOT INSIGHT
        # =====================================================
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        render_section_header(
            table_no="7",
            title="AI Copilot Insight",
            subtitle="Local rule-based copilot: không dùng OpenAI, không cần API key.",
            tags=[("tag-ai", "No API"), ("tag-entity", "Local Insight")],
        )

        c1, c2, c3, c4 = st.columns(4)

        with c1:
            run_exec = st.button("✨ Generate Executive Insight", use_container_width=True)
        with c2:
            run_creative = st.button("✨ Insight for Creative", use_container_width=True, disabled=(cr is None or cr.empty))
        with c3:
            run_audience = st.button("✨ Insight for Audience", use_container_width=True, disabled=(aud is None or aud.empty))
        with c4:
            run_ca = st.button("✨ Insight for Creative x Audience", use_container_width=True, disabled=(ca is None or ca.empty))

        if run_exec:
            st.session_state["local_exec_text"] = build_local_executive_insight(ff, breakdown_show, tl, cr=cr, aud=aud, ca=ca)

        if run_creative and cr is not None and not cr.empty:
            st.session_state["local_creative_text"] = build_local_entity_insight("Creative Insight", cr, ["creative"], raw_df=main_perf_df)

        if run_audience and aud is not None and not aud.empty:
            st.session_state["local_audience_text"] = build_local_entity_insight("Audience Insight", aud, ["audience"], raw_df=main_perf_df)

        if run_ca and ca is not None and not ca.empty:
            st.session_state["local_ca_text"] = build_local_entity_insight("Creative x Audience Insight", ca, ["creative", "audience"], raw_df=main_perf_df)

        if st.session_state["local_exec_text"]:
            render_ai_markdown_box("Executive Insight", st.session_state["local_exec_text"])

        if st.session_state["local_creative_text"]:
            render_ai_markdown_box("Creative Insight", st.session_state["local_creative_text"])

        if st.session_state["local_audience_text"]:
            render_ai_markdown_box("Audience Insight", st.session_state["local_audience_text"])

        if st.session_state["local_ca_text"]:
            render_ai_markdown_box("Creative x Audience Insight", st.session_state["local_ca_text"])

        st.markdown("</div>", unsafe_allow_html=True)

        # =====================================================
        # 8. EXPORT
        # =====================================================
        st.markdown('<div class="export-card">', unsafe_allow_html=True)
        st.markdown("### Export Report")

        export_tables = {
            "Full Funnel": ff,
            "Channel x Objective": breakdown_show,
            "Timeline": tl_show,
            "Creative Analysis": cr,
            "Audience Analysis": aud,
            "Creative x Audience": ca,
        }

        excel_file = export_to_excel(export_tables)

        st.download_button(
            label="📥 Download Excel Report",
            data=excel_file,
            file_name="marketing_copilot_report_v321.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )
        st.markdown("</div>", unsafe_allow_html=True)

    except Exception as e:
        st.error(f"Lỗi khi xử lý file: {e}")
else:
    st.info("Hãy upload raw ads data để bắt đầu phân tích.")