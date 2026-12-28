from pathlib import Path
import html
import pandas as pd
import streamlit as st

BASE = Path(__file__).parent

st.set_page_config(
    page_title="Справочник оборудования для резки металла — ООО «Станкоторг»",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded",
)

CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    color: #132238;
}

.stApp {
    background-color: #F4F6F9;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1180px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0E1B2A 0%, #15263B 100%);
    border-right: 1px solid rgba(255, 255, 255, 0.08);
}
section[data-testid="stSidebar"] * {
    color: #E6EDF5 !important;
}
section[data-testid="stSidebar"] [data-testid="stSidebarNavLink"] {
    border-radius: 10px;
    margin: 4px 8px;
    padding: 8px 12px;
    transition: background 0.15s ease;
}
section[data-testid="stSidebar"] [data-testid="stSidebarNavLink"]:hover {
    background: rgba(255, 255, 255, 0.08);
}
section[data-testid="stSidebar"] [data-testid="stSidebarNavLink"][aria-current="page"] {
    background: rgba(37, 137, 245, 0.22);
    border-left: 3px solid #38BDF8;
    font-weight: 600;
}

.sidebar-brand {
    padding: 14px 16px;
    margin: 8px 8px 16px 8px;
    background: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 12px;
}
.sidebar-brand-eyebrow {
    font-size: 11px;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #7DD3FC !important;
    font-weight: 700;
    margin-bottom: 4px;
}
.sidebar-brand-title {
    font-size: 16px;
    font-weight: 700;
    color: #FFFFFF !important;
    line-height: 1.3;
}
.sidebar-brand-sub {
    font-size: 12px;
    color: #94A3B8 !important;
    margin-top: 6px;
}

/* Hero Banner */
.hero-card {
    background: linear-gradient(135deg, #0E1B2A 0%, #153459 62%, #1D4E89 100%);
    color: #FFFFFF;
    padding: 30px 34px;
    border-radius: 18px;
    margin-bottom: 24px;
    box-shadow: 0 12px 32px rgba(14, 27, 42, 0.14);
    border: 1px solid rgba(255, 255, 255, 0.08);
}
.hero-badge {
    display: inline-block;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #7DD3FC;
    background: rgba(125, 211, 252, 0.14);
    border: 1px solid rgba(125, 211, 252, 0.28);
    padding: 4px 11px;
    border-radius: 999px;
    margin-bottom: 12px;
}
.hero-title {
    font-size: 30px;
    font-weight: 800;
    line-height: 1.18;
    margin: 0 0 12px 0;
    color: #FFFFFF;
    letter-spacing: -0.02em;
}
.hero-lead {
    font-size: 15px;
    line-height: 1.62;
    color: #D7E5F5;
    max-width: 860px;
    margin: 0;
}

/* KPI Strip */
.kpi-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 16px;
    margin-bottom: 24px;
}
.kpi-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 14px;
    padding: 18px 20px;
    box-shadow: 0 2px 10px rgba(15, 23, 42, 0.04);
}
.kpi-label {
    font-size: 12px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: #64748B;
    margin-bottom: 6px;
}
.kpi-value {
    font-size: 20px;
    font-weight: 800;
    color: #0F4C81;
    margin-bottom: 4px;
}
.kpi-note {
    font-size: 13px;
    color: #475569;
    line-height: 1.45;
}

/* Section Card */
.section-head {
    margin: 8px 0 14px 0;
}
.section-eyebrow {
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #0F4C81;
}
.section-title {
    font-size: 21px;
    font-weight: 700;
    color: #0E1B2A;
    margin: 2px 0 0 0;
}

/* Styled HTML Table */
.eng-table-wrap {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
    overflow: hidden;
    box-shadow: 0 4px 16px rgba(15, 23, 42, 0.04);
    margin: 12px 0 22px 0;
}
table.eng-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 14px;
    line-height: 1.5;
}
table.eng-table thead th {
    background: #0E1B2A;
    color: #F8FAFC;
    font-weight: 600;
    text-align: left;
    padding: 13px 16px;
    font-size: 12.5px;
    letter-spacing: 0.03em;
    text-transform: uppercase;
}
table.eng-table tbody td {
    padding: 14px 16px;
    border-bottom: 1px solid #EDF2F7;
    color: #1E293B;
    vertical-align: top;
}
table.eng-table tbody tr:last-child td {
    border-bottom: none;
}
table.eng-table tbody tr:hover td {
    background: #F8FAFC;
}
table.eng-table tbody td:first-child {
    font-weight: 700;
    color: #0F4C81;
}

/* Feature / Layout Cards */
.layout-card {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
    padding: 22px 24px;
    margin-bottom: 16px;
    box-shadow: 0 4px 16px rgba(15, 23, 42, 0.04);
}
.layout-card-title {
    font-size: 18px;
    font-weight: 700;
    color: #0E1B2A;
    margin: 0 0 14px 0;
    padding-bottom: 10px;
    border-bottom: 1px solid #EDF2F7;
}
.layout-cols {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 18px;
}
.layout-col-label {
    font-size: 11.5px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    margin-bottom: 6px;
}
.label-task { color: #0F4C81; }
.label-plus { color: #0F766E; }
.label-limit { color: #B45309; }
.layout-col-text {
    font-size: 14px;
    color: #334155;
    line-height: 1.55;
}

/* Resource Link Cards */
.link-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 14px;
    margin-top: 8px;
}
.link-card {
    display: block;
    text-decoration: none !important;
    background: #FFFFFF;
    border: 1px solid #DCE5F0;
    border-radius: 14px;
    padding: 16px 18px;
    transition: all 0.16s ease;
    box-shadow: 0 2px 8px rgba(15, 23, 42, 0.03);
}
.link-card:hover {
    border-color: #0F4C81;
    transform: translateY(-2px);
    box-shadow: 0 8px 20px rgba(15, 76, 129, 0.10);
}
.link-card-tag {
    font-size: 11px;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: #0F4C81;
    margin-bottom: 4px;
}
.link-card-title {
    font-size: 15px;
    font-weight: 700;
    color: #0E1B2A;
    margin-bottom: 4px;
}
.link-card-desc {
    font-size: 13px;
    color: #64748B;
    line-height: 1.4;
}

/* Safety Callout */
.safety-banner {
    background: #FFFBEB;
    border: 1px solid #FDE68A;
    border-left: 4px solid #D97706;
    border-radius: 12px;
    padding: 14px 18px;
    color: #78350F;
    font-size: 14px;
    line-height: 1.55;
    margin-bottom: 18px;
}

/* Footer */
.eng-footer {
    margin-top: 32px;
    padding-top: 18px;
    border-top: 1px solid #DCE3EC;
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 10px;
    font-size: 13px;
    color: #64748B;
}
.eng-footer strong {
    color: #1E293B;
}

@media (max-width: 820px) {
    .kpi-grid, .layout-cols, .link-grid {
        grid-template-columns: 1fr;
    }
    .hero-card {
        padding: 22px 20px;
    }
    .hero-title {
        font-size: 24px;
    }
}
</style>
"""

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

with st.sidebar:
    st.markdown(
        """
        <div class="sidebar-brand">
            <div class="sidebar-brand-eyebrow">Инженерный справочник</div>
            <div class="sidebar-brand-title">Резка металла и ленточные пилы</div>
            <div class="sidebar-brand-sub">ООО «Станкоторг» · Обновлено 28.12.2026</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


@st.cache_data
def load(name: str) -> pd.DataFrame:
    return pd.read_csv(BASE / "data" / name, dtype=str).fillna("")


def render_table(df: pd.DataFrame) -> None:
    if df.empty:
        st.info("Выберите хотя бы одну позицию в фильтре выше, чтобы увидеть сравнительную таблицу.")
        return
    headers = "".join(f"<th>{html.escape(str(c))}</th>" for c in df.columns)
    rows_html = []
    for _, row in df.iterrows():
        cells = "".join(f"<td>{html.escape(str(v))}</td>" for v in row.values)
        rows_html.append(f"<tr>{cells}</tr>")
    table_html = (
        '<div class="eng-table-wrap"><table class="eng-table">'
        f"<thead><tr>{headers}</tr></thead>"
        f"<tbody>{''.join(rows_html)}</tbody>"
        "</table></div>"
    )
    st.markdown(table_html, unsafe_allow_html=True)


def hero(badge: str, title: str, lead: str) -> None:
    st.markdown(
        f"""
        <div class="hero-card">
            <div class="hero-badge">{html.escape(badge)}</div>
            <h1 class="hero-title">{html.escape(title)}</h1>
            <p class="hero-lead">{html.escape(lead)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def footer() -> None:
    st.markdown(
        """
        <div class="eng-footer">
            <div><strong>Инженерный справочник ООО «Станкоторг»</strong> · Камышенко Андрей Владимирович</div>
            <div>Обновлено: 28 декабря 2026</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def overview():
    hero(
        "Сравнение технологий резки",
        "Оборудование для резки металла",
        "Для крупного сплошного проката и узкого пропила выбирают ленточнопильные станки, для быстрой серийной резки профилей с чистым торцом — дисковые отрезные, а для редких монтажных работ — абразивно-отрезные станки.",
    )

    st.markdown(
        """
        <div class="kpi-grid">
            <div class="kpi-card">
                <div class="kpi-label">Ленточнопильный станок</div>
                <div class="kpi-value">Узкий пропил 0,9–1,6 мм</div>
                <div class="kpi-note">Сплошной круг, пакеты, толстостенные трубы и экономия металла.</div>
            </div>
            <div class="kpi-card">
                <div class="kpi-label">Дисковый отрезной</div>
                <div class="kpi-value">Чистый торец под сварку</div>
                <div class="kpi-note">Быстрая серийная резка труб и профилей с повторяемой длиной.</div>
            </div>
            <div class="kpi-card">
                <div class="kpi-label">Абразивно-отрезной</div>
                <div class="kpi-value">Мобильность и монтаж</div>
                <div class="kpi-note">Нечастые резы на выезде и участке без жёстких требований к торцу.</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="section-head"><div class="section-eyebrow">Матрица сравнения</div><div class="section-title">Сопоставление типов отрезных станков</div></div>',
        unsafe_allow_html=True,
    )

    df = load("machines.csv")
    options = df["Тип станка"].unique().tolist()
    chosen = st.multiselect("Фильтр по типу станка", options, default=options)
    render_table(df[df["Тип станка"].isin(chosen)])

    st.markdown(
        '<div class="section-head"><div class="section-eyebrow">Каталоги оборудования</div><div class="section-title">Подробные разделы на stankotorg.ru</div></div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        """
        <div class="link-grid">
            <a class="link-card" href="https://stankotorg.ru/newlenta.htm" target="_blank">
                <div class="link-card-tag">Заготовительный участок</div>
                <div class="link-card-title">Ленточнопильные станки →</div>
                <div class="link-card-desc">Ручные, полуавтоматические и автоматические модели по металлу.</div>
            </a>
            <a class="link-card" href="https://stankotorg.ru/otreznye.htm" target="_blank">
                <div class="link-card-tag">Профиль и труба</div>
                <div class="link-card-title">Дисковые отрезные станки →</div>
                <div class="link-card-desc">Тихоходные станки с зубчатым диском для точного серийного реза.</div>
            </a>
            <a class="link-card" href="https://stankotorg.ru/abrazivy.htm" target="_blank">
                <div class="link-card-tag">Оснастка и расходники</div>
                <div class="link-card-title">Абразивные материалы →</div>
                <div class="link-card-desc">Отрезные и шлифовальные круги для ремонтных и монтажных задач.</div>
            </a>
        </div>
        """,
        unsafe_allow_html=True,
    )
    footer()


def layouts():
    hero(
        "Выбор конструкции",
        "Компоновка ленточнопильных станков",
        "Ручные станки оправданы для единичных и нестандартных заготовок, полуавтоматы снимают нагрузку с оператора на регулярных партиях, а автоматы окупаются на поточной нарезке одинаковых деталей.",
    )

    df = load("layouts.csv")
    choice = st.radio("Показать компоновку", ["Все"] + df["Компоновка"].tolist(), horizontal=True)
    shown = df if choice == "Все" else df[df["Компоновка"] == choice]

    for _, row in shown.iterrows():
        st.markdown(
            f"""
            <div class="layout-card">
                <div class="layout-card-title">{html.escape(row["Компоновка"])}</div>
                <div class="layout-cols">
                    <div>
                        <div class="layout-col-label label-task">Типовые задачи</div>
                        <div class="layout-col-text">{html.escape(row["Типовые задачи"])}</div>
                    </div>
                    <div>
                        <div class="layout-col-label label-plus">Преимущества</div>
                        <div class="layout-col-text">{html.escape(row["Преимущества"])}</div>
                    </div>
                    <div>
                        <div class="layout-col-label label-limit">Ограничения</div>
                        <div class="layout-col-text">{html.escape(row["Ограничения"])}</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown(
        """
        <div class="link-grid" style="grid-template-columns: 1fr;">
            <a class="link-card" href="https://stankotorg.ru/guide-ruchnoj-ili-poluavtomat-lentochka.htm" target="_blank">
                <div class="link-card-tag">Практическое руководство</div>
                <div class="link-card-title">Ручной станок или полуавтомат: где граница окупаемости →</div>
                <div class="link-card-desc">Подробный разбор выбора компоновки под сменную загрузку на stankotorg.ru.</div>
            </a>
        </div>
        """,
        unsafe_allow_html=True,
    )
    footer()


def blades():
    hero(
        "Режущий инструмент",
        "Материалы кромки и скорости ленточных полотен",
        "Марка режущей кромки определяет допустимую твёрдость и вязкость обрабатываемого металла. Длина, ширина и толщина ленты всегда подбираются строго по паспорту станка.",
    )

    st.markdown(
        '<div class="section-head"><div class="section-eyebrow">Инструмент</div><div class="section-title">Марки режущей кромки</div></div>',
        unsafe_allow_html=True,
    )
    df = load("blades.csv")
    grades = st.multiselect("Марки полотен", df["Марка"].tolist(), default=df["Марка"].tolist())
    render_table(df[df["Марка"].isin(grades)])

    st.markdown(
        '<div class="section-head"><div class="section-eyebrow">Ориентиры режимов</div><div class="section-title">Справочные диапазоны скорости полотна (м/мин)</div></div>',
        unsafe_allow_html=True,
    )
    speeds = load("speeds.csv")
    materials = st.multiselect("Материалы заготовки", speeds["Материал"].tolist(), default=speeds["Материал"].tolist())
    shown = speeds[speeds["Материал"].isin(materials)]
    render_table(shown)

    if not shown.empty:
        chart = shown.copy()
        chart["Нижняя граница, м/мин"] = pd.to_numeric(chart["Нижняя граница, м/мин"])
        chart["Верхняя граница, м/мин"] = pd.to_numeric(chart["Верхняя граница, м/мин"])
        with st.container(border=True):
            st.bar_chart(
                chart.set_index("Материал")[["Нижняя граница, м/мин", "Верхняя граница, м/мин"]],
                stack=False,
                color=["#93C5FD", "#0F4C81"],
            )

    st.caption(
        "Значения приведены как общие справочные ориентиры. Приоритет всегда имеют паспорт станка и рекомендации производителя полотна."
    )
    st.markdown(
        """
        <div class="link-grid" style="grid-template-columns: 1fr;">
            <a class="link-card" href="https://stankotorg.ru/podbor-po-modeli-stanka.htm" target="_blank">
                <div class="link-card-tag">Подбор инструмента</div>
                <div class="link-card-title">Полотна по модели станка на stankotorg.ru →</div>
                <div class="link-card-desc">Точный размер ленты и рекомендации по шагу зуба под вашу модель оборудования.</div>
            </a>
        </div>
        """,
        unsafe_allow_html=True,
    )
    footer()


def maintenance():
    hero(
        "Эксплуатация и ресурс",
        "Чек-лист обслуживания ленточнопильного станка",
        "Регулярный контроль натяжения ленты, направляющих, состояния СОЖ и щётки стружкоочистки напрямую продлевает ресурс полотна и предотвращает увод реза.",
    )

    st.markdown(
        """
        <div class="safety-banner">
            <strong>Техника безопасности:</strong> перед осмотром, регулировкой направляющих и любым обслуживанием остановите станок и полностью отключите его от электропитания согласно инструкции производителя.
        </div>
        """,
        unsafe_allow_html=True,
    )

    df = load("maintenance.csv")
    period = st.selectbox("Фильтр по периодичности", ["Все"] + df["Периодичность"].unique().tolist())
    shown = df if period == "Все" else df[df["Периодичность"] == period]

    checked = 0
    total = len(shown)
    with st.container(border=True):
        for i, row in shown.iterrows():
            val = st.checkbox(
                f"**{row['Проверка']}** ({row['Периодичность']})",
                key=f"check-{i}",
            )
            st.caption(row["Пояснение"])
            if val:
                checked += 1

    if total > 0:
        st.progress(checked / total, text=f"Выполнено проверок: {checked} из {total}")

    st.markdown(
        """
        <div class="link-grid" style="grid-template-columns: 1fr;">
            <a class="link-card" href="https://stankotorg.ru/soj.htm" target="_blank">
                <div class="link-card-tag">Расходные материалы</div>
                <div class="link-card-title">СОЖ для металлорежущих станков →</div>
                <div class="link-card-desc">Подбор и контроль концентрации смазочно-охлаждающей жидкости на stankotorg.ru.</div>
            </a>
        </div>
        """,
        unsafe_allow_html=True,
    )
    footer()


def about():
    hero(
        "О проекте",
        "Инженерный справочник ООО «Станкоторг»",
        "Справочник создан для быстрого сравнения технологий резки металла, компоновок ленточнопильных станков и базовых правил обслуживания на заготовительном участке.",
    )

    st.markdown(
        """
        <div class="layout-card">
            <div class="layout-card-title">Об авторе и редакции</div>
            <div class="layout-col-text">
                <p><strong>Автор:</strong> Камышенко Андрей Владимирович, генеральный директор ООО «Станкоторг». Выпускник машиностроительного факультета БНТУ; пять лет работал наладчиком станков с ЧПУ 7-го разряда на Минском тракторном заводе, затем — в поставках и подборе металлообрабатывающего оборудования для промышленных предприятий.</p>
                <p>Все таблицы содержат обобщённые справочные ориентиры. Окончательные характеристики, режимы и допуски определяются паспортом конкретной модели станка.</p>
                <p><strong>Обратная связь:</strong> замечания и правки по материалам справочника можно направить на <a href="mailto:info@stankotorg.ru">info@stankotorg.ru</a>.</p>
            </div>
        </div>
        <div class="link-grid" style="grid-template-columns: 1fr;">
            <a class="link-card" href="https://stankotorg.ru/spravka-saws.htm" target="_blank">
                <div class="link-card-tag">База знаний</div>
                <div class="link-card-title">Полный справочник по ленточным пилам на stankotorg.ru →</div>
                <div class="link-card-desc">Статьи по выбору оборудования, диагностике дефектов реза и эксплуатации.</div>
            </a>
        </div>
        """,
        unsafe_allow_html=True,
    )
    footer()


pages = [
    st.Page(overview, title="Сравнение станков", icon="📊", url_path="overview", default=True),
    st.Page(layouts, title="Компоновка", icon="🏗️", url_path="layouts"),
    st.Page(blades, title="Полотна и скорости", icon="⚙️", url_path="blades"),
    st.Page(maintenance, title="Обслуживание", icon="🛠️", url_path="maintenance"),
    st.Page(about, title="О справочнике", icon="📘", url_path="about"),
]
st.navigation(pages).run()
