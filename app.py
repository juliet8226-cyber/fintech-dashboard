import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd

# ─── 페이지 설정 ────────────────────────────────────────────
st.set_page_config(
    page_title="핀테크 마케팅 데이터 분석 대시보드",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── 커스텀 CSS ─────────────────────────────────────────────
st.markdown("""
<style>
    [data-testid="stAppViewContainer"] { background-color: #0f172a; }
    [data-testid="stSidebar"] { background-color: #1e293b; }
    [data-testid="stHeader"] { background-color: #0f172a; }
    h1, h2, h3 { color: #f1f5f9 !important; }
    p, li { color: #cbd5e1 !important; }
    .stMetric label { color: #94a3b8 !important; }
    .stMetric [data-testid="metric-container"] { background: #1e293b; border: 1px solid #334155; border-radius: 10px; padding: 16px; }
    div[data-testid="metric-container"] > div { color: #f1f5f9 !important; }
    .insight-box {
        background: #1e293b;
        border: 1px solid #1e3a5f;
        border-left: 4px solid #3b82f6;
        border-radius: 8px;
        padding: 14px 16px;
        margin: 8px 0;
    }
    .insight-title { font-size: 15px; font-weight: 700; color: #f1f5f9; }
    .insight-desc { font-size: 13px; color: #94a3b8; margin-top: 4px; line-height: 1.6; }
    .highlight { color: #60a5fa; font-weight: 600; }
    .section-title {
        font-size: 18px; font-weight: 700; color: #f1f5f9;
        padding: 8px 0 4px;
        border-bottom: 1px solid #334155;
        margin-bottom: 16px;
    }
</style>
""", unsafe_allow_html=True)

# ─── 집계 데이터 (실제 109,501행 분석 결과) ────────────────

# 채널별
channel_df = pd.DataFrame({
    "채널":       ["구글",    "페이스북",  "네이버검색"],
    "광고비(억)":  [68.14,    115.89,    89.14],
    "앱설치(만)":  [1088.5,   1165.1,    390.9],
    "회원가입(만)": [756.9,    810.9,     271.8],
    "계좌개설(만)": [583.2,    623.2,     209.1],
    "CPI":       [626,      995,       2280],
    "CPC":       [384,      548,       1096],
    "CTR(%)":    [0.63,     1.27,      11.08],
    "클릭→설치(%)": [61.3,    55.1,      48.1],
})

# 월별
monthly_df = pd.DataFrame({
    "월":        list(range(1, 13)),
    "월명":      ["1월","2월","3월","4월","5월","6월","7월","8월","9월","10월","11월","12월"],
    "광고비(억)":  [16.94,16.95,29.21,20.25,22.77,17.25,16.81,18.67,31.02,24.44,25.40,33.45],
    "앱설치(만)":  [194.8,179.4,262.1,209.7,225.3,192.6,192.7,204.5,268.0,230.7,220.5,264.4],
    "회원가입(만)": [135.5,125.0,182.4,145.8,156.6,134.1,134.0,142.3,186.4,160.4,153.5,183.8],
    "계좌개설(만)": [104.1,95.9,140.2,112.4,121.0,103.3,103.1,109.2,143.3,123.3,117.9,141.6],
    "CPA_계좌":   [1627,1767,2083,1801,1882,1670,1630,1709,2164,1983,2154,2362],
    "CPI":       [870,945,1114,966,1011,896,872,913,1157,1060,1152,1265],
})

# 크리에이티브 형식별
creative_df = pd.DataFrame({
    "형식":       ["영상",    "이미지",  "브랜드키워드", "일반키워드"],
    "광고비(억)":  [100.18,  83.85,   53.63,      35.51],
    "앱설치(만)":  [1278.5,  975.1,   258.9,      132.0],
    "회원가입(만)": [889.5,   678.4,   180.0,      91.8],
    "CPI":       [784,     860,     2071,       2690],
})

# 타겟팅별
target_df = pd.DataFrame({
    "타겟":        ["리타겟",   "논타겟"],
    "광고비(억)":   [154.3,    118.9],
    "앱설치(만)":   [1660.0,   984.8],
    "회원가입(만)":  [1154.7,   685.0],
    "계좌개설(만)":  [888.5,    527.0],
    "CPI":        [930,      1207],
    "CVR(%)":     [43.5,     33.5],
})

# 채널 x 타겟
ch_tg_df = pd.DataFrame({
    "조합":    ["구글\n리타겟","구글\n논타겟","페이스북\n리타겟","페이스북\n논타겟","네이버\n리타겟","네이버\n논타겟"],
    "CPI":   [563, 732, 895, 1162, 2051, 2668],
    "색상":   ["구글","구글","페이스북","페이스북","네이버","네이버"],
})

# 채널 x 크리에이티브 CPI
combo_df = pd.DataFrame({
    "조합":   ["구글+영상","구글+이미지","페이스북+영상","페이스북+이미지","네이버+브랜드","네이버+일반"],
    "CPI":  [600, 660, 954, 1048, 2071, 2690],
    "채널":  ["구글","구글","페이스북","페이스북","네이버","네이버"],
})

# 캠페인 목적 x 채널 CPA
campaign_df = pd.DataFrame({
    "조합":   ["구글\n계좌개설","구글\n회원가입","페이스북\n계좌개설","페이스북\n회원가입","네이버\n계좌개설","네이버\n회원가입"],
    "CPA":  [1055, 1314, 1676, 2091, 3848, 4787],
    "채널":  ["구글","구글","페이스북","페이스북","네이버","네이버"],
})

# 퍼널
funnel_df = pd.DataFrame({
    "단계": ["광고노출","광고클릭","앱설치","회원가입","계좌개설","첫거래","반복사용","자동이체설정","추천완료"],
    "수치": [4551447, 47028, 26445, 18397, 14156, 7244, 4617, 1012, 506],
    "전환율": ["-","CTR 1.03%","56.2%","69.6%","76.9%","51.2% ⚠","63.7%","21.9% ⚠","50.0%"],
})

# 요일별
weekday_df = pd.DataFrame({
    "요일":    ["월","화","수","목","금","토","일"],
    "앱설치":   [271, 258, 259, 246, 231, 207, 219],
    "광고비(K)": [289, 273, 271, 251, 236, 206, 220],
})

# ─── 색상 팔레트 ─────────────────────────────────────────────
CH_COLOR = {"구글": "#3b82f6", "페이스북": "#8b5cf6", "네이버": "#f59e0b", "네이버검색": "#f59e0b"}
PLOTLY_TEMPLATE = "plotly_dark"

def fig_style(fig, height=320):
    fig.update_layout(
        template=PLOTLY_TEMPLATE,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=height,
        margin=dict(l=10, r=10, t=30, b=10),
        font=dict(family="Apple SD Gothic Neo, Noto Sans KR, sans-serif", size=12, color="#94a3b8"),
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(size=11)),
    )
    fig.update_xaxes(gridcolor="#1e3a5f55", zerolinecolor="#1e3a5f")
    fig.update_yaxes(gridcolor="#1e3a5f55", zerolinecolor="#1e3a5f")
    return fig

# ─── 사이드바 ────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 📊 핀테크 분석 대시보드")
    st.markdown("**국민대학교 기말고사**")
    st.markdown("데이터 기반 의사결정을 위한 마케팅 데이터 시각화")
    st.divider()
    page = st.radio(
        "섹션 선택",
        ["📋 인사이트 개요", "📡 채널 성과", "🔻 퍼널 분석",
         "🎨 크리에이티브", "📅 시즌·요일 패턴", "🎯 타겟팅 분석"],
        index=0,
    )
    st.divider()
    st.markdown("**분석 데이터**")
    st.caption("기간: 2025.01 ~ 2025.12")
    st.caption("총 행 수: 109,501 rows")
    st.caption("채널: 구글 · 페이스북 · 네이버검색")
    st.caption("도구: Claude AI + Streamlit + Plotly")

# ─── 헤더 ───────────────────────────────────────────────────
st.markdown("# 📊 핀테크 마케팅 데이터 분석 대시보드")
st.caption("AI를 활용한 데이터 분석 및 시각화 — 10가지 인사이트 도출")

# KPI 카드
k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("💰 총 광고비", "273억원", "2025년 연간")
k2.metric("📲 총 앱설치", "2,645만건", "3채널 합계")
k3.metric("👤 총 회원가입", "1,840만건", "설치→가입 69.6%")
k4.metric("🏦 총 계좌개설", "1,416만건", "가입→계좌 76.9%")
k5.metric("💳 총 첫거래", "724만건", "계좌→거래 51.2%")
st.divider()


# ════════════════════════════════════════════════════════════
# 섹션 1: 인사이트 개요
# ════════════════════════════════════════════════════════════
if page == "📋 인사이트 개요":
    st.markdown('<div class="section-title">📋 핀테크 데이터에서 발견한 10가지 핵심 인사이트</div>', unsafe_allow_html=True)

    insights = [
        ("01", "📡", "구글 CPI 626원 — 네이버 대비 3.6배 효율적",
         "구글(626원) < 페이스북(995원) << 네이버(2,280원). 동일 예산으로 구글 집중 시 앱설치 수 최대 3.6배 확보 가능. 네이버 예산의 구글 전환 검토 필요."),
        ("02", "🔻", "계좌→첫거래 전환 51.2% — 퍼널 최대 병목",
         "설치→가입(69.6%), 가입→계좌(76.9%)는 양호하나, 계좌개설 후 실제 거래까지 절반이 이탈. 거래 유도 온보딩 UX·알림 개선 시급."),
        ("03", "🎨", "영상 CPI 784원 vs 일반키워드 2,690원 — 3.4배 격차",
         "크리에이티브 형식별 효율: 영상(784원) < 이미지(860원) << 브랜드키워드(2,071원) < 일반키워드(2,690원). 디스플레이 영상 예산 비중 확대 권장."),
        ("04", "📅", "3·9·12월 성수기 — 광고비·전환 동반 급등",
         "3월(세금환급), 9월(추석 전후), 12월(연말정산 준비) CPA 최대 2,362원으로 전월 대비 +30%. 비수기(1·7월) CPA 1,630원으로 최저. 시즌별 예산 전략 필수."),
        ("05", "🎯", "리타겟 CVR 43.5% vs 논타겟 33.5% — CPI도 23% 저렴",
         "리타겟 CPI 930원 vs 논타겟 1,207원. 구글 리타겟 클릭→설치 CVR 최고 68%. 리타겟 예산 비중 확대 시 전체 CPA 자동 개선 가능."),
        ("06", "📡", "구글 계좌개설 캠페인 CPA 1,055원 — 전체 6개 조합 중 최저",
         "구글 계좌개설(1,055원) < 구글 회원가입(1,314원) < 페이스북 계좌개설(1,676원). 네이버 회원가입(4,787원)은 최악. 구글 계좌개설 캠페인 ROI 최고."),
        ("07", "📅", "월·화요일 앱설치 토요일 대비 24% 많음",
         "월요일 평균 앱설치 271건 vs 토요일 207건(+31%). 주중(월~목) 예산 집중 전략으로 동일 비용 대비 더 많은 전환 확보 가능."),
        ("08", "🔻", "자동이체 설정률 21.9% — 2차 LTV 병목 지점",
         "첫거래→반복사용 63.7%는 양호하나, 반복→자동이체 21.9%로 잠재 LTV의 78% 이탈. 자동이체 설정 유도 리마케팅 캠페인 신설 필요."),
        ("09", "🎨", "구글+영상 CPI 600원 — 6개 조합 중 압도적 최저",
         "구글+영상(600원) → 구글+이미지(660원) → 페이스북+영상(954원) 순. 구글+영상이 네이버+일반키워드(2,690원) 대비 4.5배 효율적."),
        ("10", "📡", "구글 클릭 품질 최우수 — 클릭→설치 61.3%",
         "네이버 CTR 11.1%로 압도적이나 클릭→설치 전환 48.1%로 최하위. 구글 CTR 0.63%이지만 클릭 품질 최고(61.3%). 지표 선택 시 CTR이 아닌 CVR 기준 평가 필요."),
    ]

    for no, icon, title, desc in insights:
        st.markdown(f"""
        <div class="insight-box">
          <div class="insight-title">{icon} <span style="color:#3b82f6; font-size:13px; margin-right:6px;">#{no}</span>{title}</div>
          <div class="insight-desc">{desc}</div>
        </div>
        """, unsafe_allow_html=True)


# ════════════════════════════════════════════════════════════
# 섹션 2: 채널 성과
# ════════════════════════════════════════════════════════════
elif page == "📡 채널 성과":
    st.markdown('<div class="section-title">📡 채널별 성과 분석</div>', unsafe_allow_html=True)

    # Insight 1: 채널별 CPI
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("##### 💡 인사이트 ① — 채널별 CPI (앱설치당 비용)")
        fig = go.Figure(go.Bar(
            x=channel_df["채널"], y=channel_df["CPI"],
            marker_color=["#3b82f6","#8b5cf6","#f59e0b"],
            text=[f"{v:,}원" for v in channel_df["CPI"]],
            textposition="outside", textfont=dict(color="#f1f5f9"),
        ))
        fig.update_layout(yaxis_title="CPI (원)", xaxis_title="채널")
        st.plotly_chart(fig_style(fig), use_container_width=True)
        st.info("🔍 구글 **626원** vs 네이버 **2,280원** — 네이버는 구글 대비 **3.6배** 비효율적. 예산 재배분 필요.")

    with col2:
        st.markdown("##### 💡 인사이트 ⑩ — 채널별 클릭 품질 (클릭→설치 CVR)")
        fig2 = go.Figure()
        fig2.add_trace(go.Bar(name="CTR (%)", x=channel_df["채널"], y=channel_df["CTR(%)"], marker_color="#06b6d4", yaxis="y"))
        fig2.add_trace(go.Bar(name="클릭→설치 CVR (%)", x=channel_df["채널"], y=channel_df["클릭→설치(%)"], marker_color="#3b82f6", yaxis="y"))
        fig2.update_layout(barmode="group", legend=dict(orientation="h", y=-0.2))
        st.plotly_chart(fig_style(fig2), use_container_width=True)
        st.info("🔍 네이버 CTR 11.1%로 최고이나 클릭 품질(설치CVR 48%)은 최저. 구글이 **클릭 질** 기준 최우수.")

    st.divider()

    # 채널별 광고비 + 인사이트 6
    col3, col4 = st.columns(2)
    with col3:
        st.markdown("##### 채널별 광고비 배분 현황")
        fig3 = go.Figure(go.Pie(
            labels=channel_df["채널"],
            values=channel_df["광고비(억)"],
            hole=0.55,
            marker=dict(colors=["#3b82f6","#8b5cf6","#f59e0b"],
                        line=dict(color="#0f172a", width=3)),
            textinfo="label+percent",
            textfont=dict(size=13),
        ))
        fig3.update_layout(annotations=[dict(text="273억", x=0.5, y=0.5, font_size=18, showarrow=False, font_color="#f1f5f9")])
        st.plotly_chart(fig_style(fig3, height=300), use_container_width=True)
        st.info("🔍 페이스북 42% 최대 비중이나 효율은 2위. **구글 비중 확대**가 전체 효율 개선에 유리.")

    with col4:
        st.markdown("##### 💡 인사이트 ⑥ — 캠페인 목적 × 채널 CPA")
        colors = ["#10b981","#3b82f6","#8b5cf6","#6366f1","#f59e0b","#ef4444"]
        fig4 = go.Figure(go.Bar(
            x=campaign_df["조합"], y=campaign_df["CPA"],
            marker_color=colors,
            text=[f"{v:,}원" for v in campaign_df["CPA"]],
            textposition="outside", textfont=dict(color="#f1f5f9", size=11),
        ))
        fig4.update_layout(yaxis_title="CPA (원)")
        st.plotly_chart(fig_style(fig4), use_container_width=True)
        st.info("🔍 **구글 계좌개설 1,055원**이 최저 CPA. 네이버 회원가입 **4,787원**은 최악.")


# ════════════════════════════════════════════════════════════
# 섹션 3: 퍼널 분석
# ════════════════════════════════════════════════════════════
elif page == "🔻 퍼널 분석":
    st.markdown('<div class="section-title">🔻 퍼널 전환율 분석</div>', unsafe_allow_html=True)

    st.markdown("##### 💡 인사이트 ② ⑧ — 8단계 전환 퍼널 (병목 지점 발견)")

    fig_funnel = go.Figure(go.Funnel(
        y=funnel_df["단계"],
        x=funnel_df["수치"],
        textinfo="value+percent initial",
        textfont=dict(size=12, color="#f1f5f9"),
        marker=dict(
            color=["#1d4ed8","#2563eb","#7c3aed","#0891b2","#059669","#dc2626","#b91c1c","#7f1d1d","#581c87"],
            line=dict(color="#0f172a", width=2),
        ),
        connector=dict(line=dict(color="#334155", width=2)),
    ))
    fig_funnel.update_layout(
        template=PLOTLY_TEMPLATE,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=500,
        margin=dict(l=10, r=10, t=30, b=10),
        font=dict(color="#94a3b8"),
    )
    st.plotly_chart(fig_funnel, use_container_width=True)

    st.divider()
    col1, col2 = st.columns(2)
    with col1:
        st.error("🚨 **병목 ①**: 계좌→첫거래 **51.2%** — 약 700만 계좌 보유자가 거래를 하지 않음. 첫 거래 유도 온보딩 강화 필요.")
    with col2:
        st.error("🚨 **병목 ②**: 반복→자동이체 **21.9%** — 장기 고객 LTV의 78%가 이탈. 자동이체 설정 리마케팅 캠페인 신설 권장.")

    st.divider()
    st.markdown("##### 채널별 퍼널 전환율 비교")

    stages = ["클릭→설치 (%)", "설치→가입 (%)", "가입→계좌 (%)", "계좌→거래 (%)"]
    google  = [61.3, 69.5, 77.0, 51.2]
    facebook= [55.1, 69.6, 76.8, 51.1]
    naver   = [48.1, 69.5, 76.9, 51.2]

    fig_radar = go.Figure()
    for name, vals, color in [("구글", google, "#3b82f6"), ("페이스북", facebook, "#8b5cf6"), ("네이버", naver, "#f59e0b")]:
        fig_radar.add_trace(go.Scatterpolar(
            r=vals + [vals[0]], theta=stages + [stages[0]],
            fill="toself", name=name,
            line=dict(color=color, width=2),
            fillcolor=color.replace(")", ", 0.15)").replace("rgb", "rgba") if color.startswith("rgb") else color + "26",
        ))
    fig_radar.update_layout(
        template=PLOTLY_TEMPLATE,
        paper_bgcolor="rgba(0,0,0,0)",
        polar=dict(bgcolor="rgba(0,0,0,0)", radialaxis=dict(visible=True, range=[0, 100], gridcolor="#1e3a5f88"), angularaxis=dict(gridcolor="#1e3a5f88")),
        height=380,
        margin=dict(l=40, r=40, t=40, b=40),
        font=dict(color="#94a3b8"),
        legend=dict(bgcolor="rgba(0,0,0,0)"),
    )
    st.plotly_chart(fig_radar, use_container_width=True)
    st.info("🔍 클릭→설치 전환에서 구글(61.3%) > 페이스북(55.1%) > 네이버(48.1%). 나머지 단계는 채널 간 차이 미미.")


# ════════════════════════════════════════════════════════════
# 섹션 4: 크리에이티브
# ════════════════════════════════════════════════════════════
elif page == "🎨 크리에이티브":
    st.markdown('<div class="section-title">🎨 크리에이티브 형식 분석</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("##### 💡 인사이트 ③ — 크리에이티브 형식별 CPI")
        colors_cr = ["#10b981","#3b82f6","#f59e0b","#ef4444"]
        fig_cr = go.Figure(go.Bar(
            x=creative_df["형식"], y=creative_df["CPI"],
            marker_color=colors_cr,
            text=[f"{v:,}원" for v in creative_df["CPI"]],
            textposition="outside", textfont=dict(color="#f1f5f9"),
        ))
        fig_cr.update_layout(yaxis_title="CPI (원)")
        st.plotly_chart(fig_style(fig_cr), use_container_width=True)
        st.info("🔍 영상(784원) vs 일반키워드(2,690원) **3.4배 격차**. 디스플레이 영상 집중 투자 권장.")

    with col2:
        st.markdown("##### 💡 인사이트 ⑨ — 채널×형식 CPI 최적 조합")
        colors_combo = ["#10b981","#3b82f6","#8b5cf6","#6366f1","#f59e0b","#ef4444"]
        fig_combo = go.Figure(go.Bar(
            x=combo_df["조합"], y=combo_df["CPI"],
            marker_color=colors_combo,
            text=[f"{v:,}원" for v in combo_df["CPI"]],
            textposition="outside", textfont=dict(color="#f1f5f9", size=11),
        ))
        fig_combo.update_layout(yaxis_title="CPI (원)")
        st.plotly_chart(fig_style(fig_combo), use_container_width=True)
        st.info("🔍 **구글+영상 600원**이 전체 최저. 네이버+일반키워드(2,690원) 대비 **4.5배 효율적**.")

    st.divider()
    st.markdown("##### 크리에이티브 형식별 앱설치 / 회원가입 성과")
    fig_cr2 = go.Figure()
    fig_cr2.add_trace(go.Bar(name="앱설치 (만)", x=creative_df["형식"], y=creative_df["앱설치(만)"], marker_color="#3b82f6"))
    fig_cr2.add_trace(go.Bar(name="회원가입 (만)", x=creative_df["형식"], y=creative_df["회원가입(만)"], marker_color="#10b981"))
    fig_cr2.update_layout(barmode="group", yaxis_title="건수 (만)")
    st.plotly_chart(fig_style(fig_cr2, height=280), use_container_width=True)


# ════════════════════════════════════════════════════════════
# 섹션 5: 시즌·요일 패턴
# ════════════════════════════════════════════════════════════
elif page == "📅 시즌·요일 패턴":
    st.markdown('<div class="section-title">📅 시즌·요일별 패턴 분석</div>', unsafe_allow_html=True)

    st.markdown("##### 💡 인사이트 ④ — 월별 광고비 & 계좌개설 CPA 추이")
    fig_m = make_subplots(specs=[[{"secondary_y": True}]])
    bar_colors = ["#f59e0b" if m in [3,9,12] else "#3b82f655" for m in monthly_df["월"]]
    fig_m.add_trace(go.Bar(name="광고비 (억원)", x=monthly_df["월명"], y=monthly_df["광고비(억)"],
                           marker_color=bar_colors), secondary_y=False)
    fig_m.add_trace(go.Scatter(name="계좌개설 CPA (원)", x=monthly_df["월명"], y=monthly_df["CPA_계좌"],
                               mode="lines+markers", line=dict(color="#ef4444", width=2.5),
                               marker=dict(size=7, color=["#ef4444" if m in [3,9,12] else "#ef444488" for m in monthly_df["월"]])),
                   secondary_y=True)
    fig_m.update_layout(
        template=PLOTLY_TEMPLATE, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        height=360, margin=dict(l=10, r=10, t=30, b=10),
        font=dict(color="#94a3b8"), legend=dict(bgcolor="rgba(0,0,0,0)"),
        annotations=[dict(x=x, y=1.05, text="성수기", showarrow=False, yref="paper",
                          font=dict(color="#f59e0b", size=10)) for x in ["3월","9월","12월"]],
    )
    fig_m.update_yaxes(title_text="광고비 (억원)", gridcolor="#1e3a5f55", secondary_y=False)
    fig_m.update_yaxes(title_text="CPA (원)", gridcolor="rgba(0,0,0,0)", secondary_y=True)
    st.plotly_chart(fig_m, use_container_width=True)
    st.info("🔍 **3·9·12월(주황색 막대)** 성수기 광고비 집중 + CPA 상승. 비수기(1·7월) CPA 최저 — 비수기엔 효율 중심 운영.")

    st.divider()
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("##### 💡 인사이트 ⑦ — 요일별 평균 앱설치 & 광고비")
        fig_wd = go.Figure()
        fig_wd.add_trace(go.Bar(name="앱설치 (건)", x=weekday_df["요일"], y=weekday_df["앱설치"],
                                marker_color=["#3b82f6" if d in ["월","화"] else "#3b82f655" for d in weekday_df["요일"]]))
        fig_wd.add_trace(go.Scatter(name="광고비 (K원)", x=weekday_df["요일"], y=weekday_df["광고비(K)"],
                                    mode="lines+markers", line=dict(color="#f59e0b", width=2),
                                    yaxis="y2"))
        fig_wd.update_layout(
            yaxis=dict(title="앱설치 (건)"),
            yaxis2=dict(title="광고비 (K원)", overlaying="y", side="right", gridcolor="rgba(0,0,0,0)"),
            legend=dict(orientation="h", y=-0.2),
        )
        st.plotly_chart(fig_style(fig_wd, height=300), use_container_width=True)
        st.info("🔍 **월·화요일** 앱설치 최다. 토요일 최저(207건) — 주중 집중 운영 전략 유효.")

    with col2:
        st.markdown("##### 월별 앱설치 성수기 패턴")
        install_colors = ["#f59e0b" if m in [3,9,12] else "#06b6d4" for m in monthly_df["월"]]
        fig_mi = go.Figure(go.Bar(
            x=monthly_df["월명"], y=monthly_df["앱설치(만)"],
            marker_color=install_colors,
            text=[f"{v:.0f}만" for v in monthly_df["앱설치(만)"]],
            textposition="outside", textfont=dict(size=10, color="#f1f5f9"),
        ))
        fig_mi.update_layout(yaxis_title="앱설치 (만건)")
        st.plotly_chart(fig_style(fig_mi, height=300), use_container_width=True)
        st.info("🔍 **3월 262만, 9월 268만, 12월 264만**이 연간 최고 성과. 성수기 사전 예산 확보 필수.")


# ════════════════════════════════════════════════════════════
# 섹션 6: 타겟팅 분석
# ════════════════════════════════════════════════════════════
elif page == "🎯 타겟팅 분석":
    st.markdown('<div class="section-title">🎯 타겟팅 전략 분석</div>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("##### 💡 인사이트 ⑤ — 리타겟 vs 논타겟 CPI 비교")
        fig_tg = go.Figure(go.Bar(
            x=target_df["타겟"], y=target_df["CPI"],
            marker_color=["#10b981","#ef4444"],
            text=[f"{v:,}원" for v in target_df["CPI"]],
            textposition="outside", textfont=dict(color="#f1f5f9", size=14),
            width=0.4,
        ))
        fig_tg.update_layout(yaxis_title="CPI (원)")
        st.plotly_chart(fig_style(fig_tg, height=300), use_container_width=True)
        st.success("🔍 리타겟 **930원** vs 논타겟 **1,207원** — 리타겟이 **23% 저렴**하고 CVR도 30%p 높음.")

    with col2:
        st.markdown("##### 채널 × 타겟팅 CPI 상세")
        colors_ct = ["#10b981","#3b82f6","#a78bfa","#6366f1","#fbbf24","#ef4444"]
        fig_ct = go.Figure(go.Bar(
            x=ch_tg_df["조합"], y=ch_tg_df["CPI"],
            marker_color=colors_ct,
            text=[f"{v:,}원" for v in ch_tg_df["CPI"]],
            textposition="outside", textfont=dict(color="#f1f5f9", size=11),
        ))
        fig_ct.update_layout(yaxis_title="CPI (원)")
        st.plotly_chart(fig_style(fig_ct, height=300), use_container_width=True)
        st.success("🔍 **구글 리타겟 563원** 전체 최저. 모든 채널에서 리타겟 > 논타겟 효율.")

    st.divider()
    st.markdown("##### 타겟팅별 퍼널 성과 요약")
    summary_df = pd.DataFrame({
        "타겟 유형": ["리타겟 ✅", "논타겟 ⚠️"],
        "총 광고비": ["154.3억원", "118.9억원"],
        "앱설치":   ["1,660만건", "984.8만건"],
        "회원가입":  ["1,154.7만건", "685.0만건"],
        "계좌개설":  ["888.5만건", "527.0만건"],
        "CPI":    ["930원 🥇", "1,207원"],
        "클릭→설치 CVR": ["43.5% 🥇", "33.5%"],
    })
    st.dataframe(summary_df, use_container_width=True, hide_index=True)
    st.info("🔍 리타겟이 광고비 30% 더 투입했으나 앱설치는 **68% 더 많이** 창출. 리타겟 예산 비중 최우선 확대 권장.")

    st.divider()
    st.markdown("##### 타겟팅별 광고비 대비 성과 버블차트")
    bubble_df = pd.DataFrame({
        "채널_타겟": ["구글 리타겟","구글 논타겟","페이스북 리타겟","페이스북 논타겟","네이버 리타겟","네이버 논타겟"],
        "CPI": [563, 732, 895, 1162, 2051, 2668],
        "CVR": [68.0, 52.4, 61.3, 47.2, 53.4, 41.1],
        "광고비(억)": [38.5, 29.6, 65.4, 50.5, 50.4, 38.7],
        "채널": ["구글","구글","페이스북","페이스북","네이버","네이버"],
    })
    color_map = {"구글": "#3b82f6", "페이스북": "#8b5cf6", "네이버": "#f59e0b"}
    fig_bubble = px.scatter(
        bubble_df, x="CPI", y="CVR", size="광고비(억)", color="채널",
        text="채널_타겟", size_max=60,
        color_discrete_map=color_map,
        labels={"CPI": "CPI (원, 낮을수록 좋음)", "CVR": "클릭→설치 CVR (%, 높을수록 좋음)"},
    )
    fig_bubble.update_traces(textposition="top center", textfont=dict(size=10, color="#f1f5f9"))
    fig_bubble.update_layout(
        template=PLOTLY_TEMPLATE, paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        height=380, margin=dict(l=10, r=10, t=30, b=10),
        font=dict(color="#94a3b8"), legend=dict(bgcolor="rgba(0,0,0,0)"),
    )
    fig_bubble.update_xaxes(gridcolor="#1e3a5f55")
    fig_bubble.update_yaxes(gridcolor="#1e3a5f55")
    st.plotly_chart(fig_bubble, use_container_width=True)
    st.info("🔍 버블 왼쪽 위(낮은 CPI + 높은 CVR)일수록 최고 효율. **구글 리타겟**이 이상적 위치 점유.")


# 푸터
st.divider()
st.caption("📊 국민대학교 데이터 기반 의사결정을 위한 마케팅 데이터 시각화 기말고사 | 분석 도구: Claude AI | 시각화: Streamlit + Plotly")
