from pathlib import Path
import pandas as pd
import streamlit as st

BASE = Path(__file__).parent
st.set_page_config(page_title="Справочник оборудования для резки металла", page_icon="🏭", layout="wide")

@st.cache_data
def load(name):
    return pd.read_csv(BASE / "data" / name, dtype=str).fillna("")

def footer():
    st.divider()
    st.caption("Камышенко Андрей Владимирович, ООО «Станкоторг». Обновлено 28.12.2026.")

def overview():
    st.title("Оборудование для резки металла")
    st.write("Справочник сравнивает ленточнопильные, дисковые и абразивно-отрезные станки. Для крупного сплошного проката обычно применяют ленточнопильные станки, для быстрой серийной резки небольших профилей — дисковые, для редких монтажных работ — абразивные.")
    df = load("machines.csv")
    options = df["Тип станка"].unique().tolist()
    chosen = st.multiselect("Показать типы станков", options, default=options)
    st.dataframe(df[df["Тип станка"].isin(chosen)], hide_index=True, use_container_width=True)
    cols = st.columns(3)
    cols[0].link_button("Ленточнопильные станки", "https://stankotorg.ru/newlenta.htm")
    cols[1].link_button("Дисковые отрезные станки", "https://stankotorg.ru/otreznye.htm")
    cols[2].link_button("Абразивные материалы", "https://stankotorg.ru/abrazivy.htm")
    footer()

def layouts():
    st.title("Компоновка ленточнопильных станков")
    st.write("Ручные станки подходят для единичных работ. Полуавтоматы и автоматы используют там, где повторяется резка одинаковых заготовок.")
    df = load("layouts.csv")
    choice = st.radio("Компоновка", ["Все"] + df["Компоновка"].tolist(), horizontal=True)
    shown = df if choice == "Все" else df[df["Компоновка"] == choice]
    for _, row in shown.iterrows():
        with st.container(border=True):
            st.subheader(row["Компоновка"])
            a, b, c = st.columns(3)
            a.markdown("**Типовые задачи**")
            a.write(row["Типовые задачи"])
            b.markdown("**Преимущества**")
            b.write(row["Преимущества"])
            c.markdown("**Ограничения**")
            c.write(row["Ограничения"])
    st.markdown("[Ручной станок или полуавтомат](https://stankotorg.ru/guide-ruchnoj-ili-poluavtomat-lentochka.htm)")
    footer()

def blades():
    st.title("Материалы режущей кромки ленточных полотен")
    st.write("Марка режущей кромки определяет, с какими материалами работает полотно. Размеры полотна должны соответствовать паспорту станка.")
    df = load("blades.csv")
    grades = st.multiselect("Марки полотен", df["Марка"].tolist(), default=df["Марка"].tolist())
    st.dataframe(df[df["Марка"].isin(grades)], hide_index=True, use_container_width=True)
    st.subheader("Справочные скорости полотна")
    speeds = load("speeds.csv")
    materials = st.multiselect("Материалы", speeds["Материал"].tolist(), default=speeds["Материал"].tolist())
    shown = speeds[speeds["Материал"].isin(materials)]
    st.dataframe(shown, hide_index=True, use_container_width=True)
    if not shown.empty:
        chart = shown.copy()
        chart["Нижняя граница, м/мин"] = pd.to_numeric(chart["Нижняя граница, м/мин"])
        chart["Верхняя граница, м/мин"] = pd.to_numeric(chart["Верхняя граница, м/мин"])
        st.bar_chart(chart.set_index("Материал")[["Нижняя граница, м/мин", "Верхняя граница, м/мин"]], stack=False)
    st.caption("Значения приведены как справочные ориентиры. Приоритет имеют паспорт станка и документация производителя полотна.")
    st.markdown("[Полотна по модели станка](https://stankotorg.ru/podbor-po-modeli-stanka.htm)")
    footer()

def maintenance():
    st.title("Обслуживание ленточнопильного станка")
    st.warning("Перед осмотром и обслуживанием остановите станок и отключите его от питания согласно инструкции производителя.")
    df = load("maintenance.csv")
    period = st.selectbox("Периодичность", ["Все"] + df["Периодичность"].unique().tolist())
    shown = df if period == "Все" else df[df["Периодичность"] == period]
    for i, row in shown.iterrows():
        st.checkbox(row["Проверка"], key=f"check-{i}", help=row["Пояснение"])
        st.caption(row["Пояснение"])
    st.markdown("[СОЖ для станков](https://stankotorg.ru/soj.htm)")
    footer()

def about():
    st.title("О справочнике")
    st.write("Справочник подготовлен для сравнения оборудования заготовительного участка. Все таблицы содержат общие сведения; характеристики конкретной модели указаны в её паспорте.")
    st.write("Автор: Камышенко Андрей Владимирович, ООО «Станкоторг».")
    st.markdown("[Справочник по ленточным пилам](https://stankotorg.ru/spravka-saws.htm)")
    st.write("Замечания и правки по материалам справочника: info@stankotorg.ru.")
    footer()

pages = [
    st.Page(overview, title="Сравнение станков", url_path="overview", default=True),
    st.Page(layouts, title="Компоновка", url_path="layouts"),
    st.Page(blades, title="Полотна", url_path="blades"),
    st.Page(maintenance, title="Обслуживание", url_path="maintenance"),
    st.Page(about, title="О справочнике", url_path="about"),
]
st.navigation(pages).run()
