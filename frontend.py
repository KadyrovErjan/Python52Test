import streamlit as st
import pandas as pd

st.set_page_config(page_title="АвтоДом — каталог автомобилей", page_icon="🚗", layout="wide")

# ---------- Данные ----------
CARS = [
    dict(id=1, brand="Toyota", model="Camry", year=2022, price=28500, body="Седан", fuel="Бензин", gearbox="Автомат", mileage=34000, hp=181, color="#1f3a4d", desc="Комфортный семейный седан с экономичным мотором и богатой комплектацией."),
    dict(id=2, brand="Toyota", model="Land Cruiser Prado", year=2021, price=52000, body="Внедорожник", fuel="Дизель", gearbox="Автомат", mileage=48000, hp=204, color="#4a4a3f", desc="Рамный внедорожник для города и бездорожья, высокая проходимость."),
    dict(id=3, brand="BMW", model="X5", year=2020, price=47000, body="Внедорожник", fuel="Дизель", gearbox="Автомат", mileage=62000, hp=265, color="#2b2d42", desc="Премиальный кроссовер: динамика, комфорт и отличная управляемость."),
    dict(id=4, brand="BMW", model="320i", year=2019, price=24500, body="Седан", fuel="Бензин", gearbox="Автомат", mileage=71000, hp=184, color="#5c677d", desc="Спортивный седан с задним приводом и точным рулевым управлением."),
    dict(id=5, brand="Mercedes-Benz", model="E200", year=2021, price=39800, body="Седан", fuel="Бензин", gearbox="Автомат", mileage=41000, hp=197, color="#3d405b", desc="Бизнес-седан с мягкой подвеской и современной мультимедиа."),
    dict(id=6, brand="Tesla", model="Model 3", year=2022, price=33900, body="Седан", fuel="Электро", gearbox="Автомат", mileage=22000, hp=283, color="#7a1f2b", desc="Электромобиль с запасом хода до 500 км и автопилотом."),
    dict(id=7, brand="Hyundai", model="Tucson", year=2023, price=27900, body="Кроссовер", fuel="Бензин", gearbox="Автомат", mileage=12000, hp=156, color="#386641", desc="Практичный городской кроссовер с большим багажником."),
    dict(id=8, brand="Kia", model="Sportage", year=2022, price=26400, body="Кроссовер", fuel="Гибрид", gearbox="Автомат", mileage=26000, hp=230, color="#6a4c93", desc="Гибридный кроссовер с низким расходом топлива."),
    dict(id=9, brand="Honda", model="Fit", year=2018, price=9800, body="Хэтчбек", fuel="Гибрид", gearbox="Вариатор", mileage=89000, hp=137, color="#bc6c25", desc="Компактный и очень экономичный городской автомобиль."),
    dict(id=10, brand="Lexus", model="RX 350", year=2020, price=43500, body="Кроссовер", fuel="Бензин", gearbox="Автомат", mileage=55000, hp=296, color="#22333b", desc="Тихий и надёжный премиальный кроссовер."),
    dict(id=11, brand="Volkswagen", model="Golf", year=2019, price=15700, body="Хэтчбек", fuel="Бензин", gearbox="Механика", mileage=76000, hp=150, color="#0b525b", desc="Классический «гольф»: отличная управляемость и качество сборки."),
    dict(id=12, brand="Subaru", model="Forester", year=2021, price=25900, body="Кроссовер", fuel="Бензин", gearbox="Вариатор", mileage=43000, hp=185, color="#3a5a40", desc="Полный привод и высокий клиренс для любых дорог."),
]
df = pd.DataFrame(CARS)
df["name"] = df["brand"] + " " + df["model"] + " " + df["year"].astype(str)

# ---------- Стили ----------
st.markdown(
    """
    <style>
    .block-container {padding-top: 2rem; max-width: 1200px;}
    .hero {background: linear-gradient(120deg,#12263a 0%,#1f3a4d 60%,#2e5266 100%);
           color:#fff; padding: 2.4rem 2.2rem; border-radius: 16px; margin-bottom: 1.5rem;}
    .hero h1 {margin:0 0 .4rem 0; font-size: 2.3rem; color:#fff;}
    .hero p {margin:0; font-size:1.05rem; color:#d6e2ea;}
    .car-banner {height: 110px; border-radius: 10px; display:flex; align-items:flex-end;
                 padding: 10px 14px; color:#fff; font-size:2.6rem; margin-bottom:.6rem;}
    .car-title {font-size:1.1rem; font-weight:700; margin:0;}
    .car-price {font-size:1.35rem; font-weight:800; color:#1f7a5a; margin:.2rem 0;}
    .specs {color:#6b7785; font-size:.88rem; margin-bottom:.4rem;}
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- Состояние ----------
if "fav" not in st.session_state:
    st.session_state.fav = set()


def fmt_price(x: float) -> str:
    return f"{x:,.0f}".replace(",", " ") + " $"


def car_card(car: pd.Series):
    with st.container(border=True):
        st.markdown(
            f'<div class="car-banner" style="background:{car["color"]}">🚘</div>',
            unsafe_allow_html=True,
        )
        st.markdown(f'<p class="car-title">{car["brand"]} {car["model"]}</p>', unsafe_allow_html=True)
        st.markdown(f'<p class="car-price">{fmt_price(car["price"])}</p>', unsafe_allow_html=True)
        st.markdown(
            f'<p class="specs">{car["year"]} • {car["mileage"]:,} км • {car["fuel"]} • {car["gearbox"]}</p>'.replace(",", " "),
            unsafe_allow_html=True,
        )
        with st.expander("Подробнее"):
            st.write(car["desc"])
            c1, c2 = st.columns(2)
            c1.metric("Мощность", f'{car["hp"]} л.с.')
            c2.metric("Кузов", car["body"])
        is_fav = car["id"] in st.session_state.fav
        label = "💔 Убрать из избранного" if is_fav else "❤️ В избранное"
        if st.button(label, key=f"fav_{car['id']}", use_container_width=True):
            if is_fav:
                st.session_state.fav.discard(car["id"])
            else:
                st.session_state.fav.add(car["id"])
            st.rerun()


def grid(data: pd.DataFrame, cols: int = 3):
    rows = [data.iloc[i : i + cols] for i in range(0, len(data), cols)]
    for chunk in rows:
        columns = st.columns(cols)
        for col, (_, car) in zip(columns, chunk.iterrows()):
            with col:
                car_card(car)


# ---------- Навигация ----------
st.sidebar.title("🚗 АвтоДом")
page = st.sidebar.radio(
    "Меню",
    ["Каталог", "Избранное", "Сравнение", "Кредит-калькулятор", "Контакты"],
)
st.sidebar.caption(f"В избранном: {len(st.session_state.fav)}")

# ---------- Страницы ----------
if page == "Каталог":
    st.markdown(
        '<div class="hero"><h1>Найдите свой автомобиль</h1>'
        "<p>Проверенные авто с пробегом и новые. Гарантия, кредит, обмен.</p></div>",
        unsafe_allow_html=True,
    )

    st.sidebar.header("Фильтры")
    brands = st.sidebar.multiselect("Марка", sorted(df["brand"].unique()))
    bodies = st.sidebar.multiselect("Кузов", sorted(df["body"].unique()))
    fuels = st.sidebar.multiselect("Топливо", sorted(df["fuel"].unique()))
    pmin, pmax = int(df["price"].min()), int(df["price"].max())
    price_range = st.sidebar.slider("Цена, $", pmin, pmax, (pmin, pmax), step=500)
    search = st.sidebar.text_input("Поиск по названию")
    sort = st.sidebar.selectbox(
        "Сортировка",
        ["Сначала дешёвые", "Сначала дорогие", "Сначала новые", "Меньший пробег"],
    )

    f = df.copy()
    if brands:
        f = f[f["brand"].isin(brands)]
    if bodies:
        f = f[f["body"].isin(bodies)]
    if fuels:
        f = f[f["fuel"].isin(fuels)]
    f = f[f["price"].between(*price_range)]
    if search:
        f = f[f["name"].str.contains(search, case=False)]

    sort_map = {
        "Сначала дешёвые": ("price", True),
        "Сначала дорогие": ("price", False),
        "Сначала новые": ("year", False),
        "Меньший пробег": ("mileage", True),
    }
    col, asc = sort_map[sort]
    f = f.sort_values(col, ascending=asc)

    st.subheader(f"Найдено автомобилей: {len(f)}")
    if f.empty:
        st.info("По вашим фильтрам ничего не найдено. Попробуйте изменить параметры.")
    else:
        grid(f)

elif page == "Избранное":
    st.title("❤️ Избранное")
    fav = df[df["id"].isin(st.session_state.fav)]
    if fav.empty:
        st.info("Пока пусто. Добавляйте понравившиеся авто из каталога.")
    else:
        grid(fav)

elif page == "Сравнение":
    st.title("⚖️ Сравнение автомобилей")
    chosen = st.multiselect("Выберите от 2 до 3 автомобилей", df["name"].tolist(), max_selections=3)
    if len(chosen) < 2:
        st.info("Выберите минимум два автомобиля.")
    else:
        sel = df[df["name"].isin(chosen)].set_index("name")
        table = sel[["price", "year", "mileage", "body", "fuel", "gearbox", "hp"]].copy()
        table.columns = ["Цена, $", "Год", "Пробег, км", "Кузов", "Топливо", "КПП", "Мощность, л.с."]
        st.dataframe(table.T.astype(str), use_container_width=True)
        st.bar_chart(sel["price"])

elif page == "Кредит-калькулятор":
    st.title("💰 Кредит-калькулятор")
    car_name = st.selectbox("Автомобиль", df["name"].tolist())
    price = float(df.loc[df["name"] == car_name, "price"].iloc[0])
    c1, c2, c3 = st.columns(3)
    down_pct = c1.slider("Первый взнос, %", 0, 80, 20)
    years = c2.slider("Срок, лет", 1, 7, 3)
    rate = c3.slider("Ставка, % годовых", 0.0, 30.0, 12.0, step=0.5)

    loan = price * (1 - down_pct / 100)
    n = years * 12
    r = rate / 100 / 12
    monthly = loan / n if r == 0 else loan * r / (1 - (1 + r) ** -n)
    total = monthly * n

    m1, m2, m3 = st.columns(3)
    m1.metric("Ежемесячный платёж", fmt_price(monthly))
    m2.metric("Сумма кредита", fmt_price(loan))
    m3.metric("Переплата", fmt_price(total - loan))
    st.caption(f"Стоимость авто: {fmt_price(price)}. Расчёт ориентировочный.")

elif page == "Контакты":
    st.title("📞 Контакты")
    left, right = st.columns([1, 1])
    with left:
        st.markdown(
            """
            **АвтоДом**  
            г. Бишкек, ул. Примерная, 1  
            Телефон: +996 555 00-00-00  
            Email: info@avtodom.example  

            **Часы работы:** ежедневно с 9:00 до 19:00
            """
        )
    with right:
        with st.form("contact_form", clear_on_submit=True):
            name = st.text_input("Ваше имя")
            phone = st.text_input("Телефон")
            car = st.selectbox("Интересующий автомобиль", ["Не выбран"] + df["name"].tolist())
            msg = st.text_area("Сообщение")
            ok = st.form_submit_button("Отправить заявку")
        if ok:
            if not name or not phone:
                st.error("Укажите имя и телефон, чтобы мы могли связаться с вами.")
            else:
                st.success(f"Спасибо, {name}! Мы перезвоним вам в ближайшее время.")

st.divider()
st.caption("© 2026 АвтоДом. Все права защищены.")
