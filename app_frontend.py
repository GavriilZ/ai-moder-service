import streamlit as st
import requests

# 1. Настройка страницы во весь экран
st.set_page_config(page_title="ИИ Панель Модерации", layout="wide")

# URL бэкенда
BACKEND_URL = "http://localhost:8080/predict"

# 2. КРАСИВОЕ БОКОВОЕ МЕНЮ (SIDEBAR) С УЛУЧШЕННЫМ ДИЗАЙНОМ
with st.sidebar:
    st.markdown("## ⚙️ Управление дизайном")
    st.markdown("---")
    
    # Режим отображения устройства
    st.markdown("### 💻 Устройство")
    device_version = st.radio(
        "Устройство:",
        ["💻 Компьютер / Ноутбук", "📱 Мобильный телефон"],
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    
    # 🌟 ГЛАВНЫЙ ВЫБОР СТИЛЯ САЙТА
    st.markdown("### 🎨 Художественный стиль")
    site_style = st.radio(
        "Стиль:",
        ["🌆 Современный Мегаполис", "✨ Сказочное Королевство", "🛠️ Классический строгий"],
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    
    # 🖼️ ВЫБОР ФОНА В ЗАВИСИМОСТИ ОТ СТИЛЯ
    st.markdown("### 🖼️ Выбор фона")
    if site_style == "🌆 Современный Мегаполис":
        bg_choice = st.selectbox(
            "Фон:",
            ["🌌 Ночной Киберпанк (Темный)", "🏙️ Небоскребы в тумане (Светлый)", "🌃 Огни ночного города"]
        )
    elif site_style == "✨ Сказочное Королевство":
        bg_choice = st.selectbox(
            "Фон:",
            ["🔮 Волшебный вечер (Темный)", "🧚 Сказочный рассвет (Светлый)", "🌌 Звездная пыль"]
        )
    else:
        bg_choice = st.selectbox(
            "Фон:",
            ["🌚 Стандартный темный", "🌞 Стандартный светлый"]
        )

    st.markdown("---")
    
    # 🌈 НОВЫЙ РАЗДЕЛ – ВЫБОР ЦВЕТА НЕОНА
    st.markdown("### 🌈 Цвет неона (по желанию)")
    neon_color = st.color_picker("Выберите свой цвет неона", value="#00f2fe")
    # Если пользователь выбрал цвет, отличный от дефолтного, будем его использовать.
    # Для удобства будем считать, что если цвет не равен "#00f2fe" (дефолтный), то пользователь его изменил.
    # Но можно просто всегда использовать выбранный цвет, если он не пустой.
    # Так как color_picker всегда возвращает строку, проверим, не равен ли он начальному значению.
    # Однако мы можем дать возможность сбросить до автоматического – для этого добавим чекбокс "Использовать автоматический цвет"
    use_auto_color = st.checkbox("Использовать автоматический цвет из темы", value=True)
    if use_auto_color:
        neon_color = None  # значит, используем цвета из темы
    else:
        # сохраняем выбранный цвет
        pass

# 3. НАСТРОЙКА ЦВЕТОВЫХ ГАММ И СТИЛЕЙ ДЛЯ КАЖДОГО РЕЖИМА
# Инициализация переменных по умолчанию
body_bg = "linear-gradient(135deg, #0e1117 0%, #161b22 100%)"
form_bg = "rgba(22, 27, 34, 0.8)"
text_color = "#ffffff"
border_color = "rgba(48, 54, 61, 0.7)"
card_shadow = "0 8px 32px 0 rgba(0, 0, 0, 0.3)"
backdrop_filter = "blur(8px)"

# Логика стилей для "Современного Мегаполиса" (Небоскребы, неон)
if site_style == "🌆 Современный Мегаполис":
    if bg_choice == "🌌 Ночной Киберпанк (Темный)":
        body_bg = "linear-gradient(180deg, #09090e 0%, #140b24 50%, #05141c 100%)"
        form_bg = "rgba(15, 12, 30, 0.75)"
        border_color = "rgba(0, 242, 254, 0.4)" # Кибер-бирюзовый неон
        card_shadow = "0 0 25px rgba(0, 242, 254, 0.2), 0 8px 32px 0 rgba(0, 0, 0, 0.5)"
    elif bg_choice == "🏙️ Небоскребы в тумане (Светлый)":
        body_bg = "linear-gradient(135deg, #eef2f3 0%, #8e9eab 100%)"
        form_bg = "rgba(255, 255, 255, 0.75)"
        text_color = "#1e293b"
        border_color = "rgba(142, 158, 171, 0.5)"
        card_shadow = "0 8px 32px 0 rgba(142, 158, 171, 0.3)"
    else: # Огни ночного города
        body_bg = "linear-gradient(135deg, #0f2027 0%, #203a43 50%, #2c5364 100%)"
        form_bg = "rgba(15, 32, 39, 0.8)"
        border_color = "rgba(255, 0, 128, 0.4)" # Розовый неон
        card_shadow = "0 0 20px rgba(255, 0, 128, 0.15)"

# Логика стилей для "Сказочного Королевства" (Магия, золото, мягкие цвета)
elif site_style == "✨ Сказочное Королевство":
    if bg_choice == "🔮 Волшебный вечер (Темный)":
        body_bg = "linear-gradient(135deg, #1d0936 0%, #4a154b 50%, #1a052e 100%)"
        form_bg = "rgba(45, 15, 65, 0.65)"
        border_color = "rgba(255, 215, 0, 0.4)" # Волшебное золото
        card_shadow = "0 0 30px rgba(255, 215, 0, 0.2), 0 10px 40px rgba(0,0,0,0.4)"
    elif bg_choice == "🧚 Сказочный рассвет (Светлый)":
        body_bg = "linear-gradient(135deg, #fef7e3 0%, #f7ceeb 50%, #cae7fa 100%)"
        form_bg = "rgba(255, 255, 255, 0.7)"
        text_color = "#4c1d95" # Магический фиолетовый текст
        border_color = "rgba(247, 206, 235, 0.8)"
        card_shadow = "0 10px 30px rgba(218, 119, 242, 0.2)"
    else: # Звездная пыль
        body_bg = "linear-gradient(45deg, #000428 0%, #004e92 100%)"
        form_bg = "rgba(0, 4, 40, 0.75)"
        border_color = "rgba(255, 255, 255, 0.5)"
        card_shadow = "0 0 25px rgba(255, 255, 255, 0.2)"

# Строгий стиль
else:
    if bg_choice == "🌚 Стандартный темный":
        body_bg = "#0e1117"
        form_bg = "#161b22"
        border_color = "#30363d"
    else:
        body_bg = "#ffffff"
        form_bg = "#f6f8fa"
        text_color = "#000000"
        border_color = "#d0d7de"
        card_shadow = "none"

# 4. ЕСЛИ ПОЛЬЗОВАТЕЛЬ ВЫБРАЛ СВОЙ ЦВЕТ НЕОНА – ПЕРЕОПРЕДЕЛЯЕМ border_color И card_shadow
def hex_to_rgb(hex_color):
    hex_color = hex_color.lstrip('#')
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

if neon_color is not None:
    r, g, b = hex_to_rgb(neon_color)
    # Задаём полупрозрачный цвет границы (0.4) и тень с размытием
    border_color = f"rgba({r}, {g}, {b}, 0.6)"  # более насыщенная граница
    card_shadow = f"0 0 30px rgba({r}, {g}, {b}, 0.3), 0 8px 32px 0 rgba(0,0,0,0.4)"
    # Также можно изменить цвет текста для контраста, но оставим как есть

# Применяем CSS стили, включая 125% масштаб для ПК
st.markdown(f"""
    <style>
    /* Настройка фона всей страницы */
    .stApp {{
        background: {body_bg} !important;
        color: {text_color} !important;
    }}
    
    .block-container {{
        max-width: 100% !important;
        padding-left: 4rem !important;
        padding-right: 4rem !important;
    }}
    
    /* 📈 ГЛОБАЛЬНЫЙ МАСШТАБ 125% */
    html, body, [data-testid="stAppViewContainer"], .stWidgetProp {{
        font-size: 19px !important;
    }}
    h1 {{ font-size: 2.6rem !important; font-weight: 700 !important; color: {text_color} !important; }}
    h2 {{ font-size: 2.1rem !important; color: {text_color} !important; }}
    h3 {{ font-size: 1.6rem !important; color: {text_color} !important; }}
    
    div[data-testid="stMarkdownContainer"] p {{
        font-size: 1.15rem !important;
        font-weight: 500 !important;
        color: {text_color} !important;
    }}
    
    input, select, textarea, button {{
        font-size: 1.1rem !important;
    }}
    
    /* СТИЛИЗАЦИЯ ФОРМЫ (Эффект стекла Glassmorphism) */
    div[data-testid="stForm"] {{
        background: {form_bg} !important;
        border: 2px solid {border_color} !important;
        border-radius: 16px !important;
        padding: 2.5rem !important;
        box-shadow: {card_shadow} !important;
        backdrop-filter: {backdrop_filter} !important;
        -webkit-backdrop-filter: {backdrop_filter} !important;
    }}

    /* 🔴 СТИЛЬ ДЛЯ КРАСНЫХ ЖИРНЫХ ЗВЁЗДОЧЕК */
    .required-star {{
        color: #ff0000 !important;
        font-weight: 900 !important;
        font-size: 1.3em !important;
        margin-left: 2px;
    }}
    </style>

    <!-- СКРИПТ: ОБВЁРТЫВАЕМ ВСЕ ЗВЁЗДОЧКИ В МЕТКАХ В SPAN С КЛАССОМ required-star -->
    <script>
        function makeStarsRed() {{
            const labels = document.querySelectorAll('label');
            for (let lbl of labels) {{
                if (lbl.innerHTML.includes('*') && !lbl.innerHTML.includes('required-star')) {{
                    lbl.innerHTML = lbl.innerHTML.replace(/\*/g, '<span class="required-star">*</span>');
                }}
            }}
        }}

        document.addEventListener('DOMContentLoaded', makeStarsRed);

        const observer = new MutationObserver(function(mutations) {{
            for (let mutation of mutations) {{
                if (mutation.addedNodes.length > 0) {{
                    setTimeout(makeStarsRed, 100);
                }}
            }}
        }});
        observer.observe(document.body, {{ childList: true, subtree: true }});
    </script>

    <!-- СКРИПТ ДЛЯ СКРЫТИЯ ПУНКТА "ВЫБОР ТЕМЫ" В МЕНЮ С ТРОЕТОЧИЕМ -->
    <script>
        function hideThemeMenuItem() {{
            const menuItems = document.querySelectorAll('[role="menuitem"]');
            for (let item of menuItems) {{
                const txt = item.textContent || '';
                if (txt.includes('Change theme') || txt.includes('Сменить тему')) {{
                    item.style.display = 'none';
                }}
            }}
        }}

        document.addEventListener('DOMContentLoaded', hideThemeMenuItem);

        const observer2 = new MutationObserver(function(mutations) {{
            for (let mutation of mutations) {{
                if (mutation.addedNodes.length > 0) {{
                    setTimeout(hideThemeMenuItem, 50);
                }}
            }}
        }});
        observer2.observe(document.body, {{ childList: true, subtree: true }});
    </script>
""", unsafe_allow_html=True)

# Заголовок сайта с изменяющейся иконкой
icon = "🌆" if site_style == "🌆 Современный Мегаполис" else ("✨" if site_style == "✨ Сказочное Королевство" else "🛡️")
st.title(f"{icon} Система автоматической отправки жалоб")
st.write("Заполните форму ниже для регистрации жалобы и её автоматической отправки администрации ресурса.")

# Начинаем построение формы
with st.form("extended_report_form"):
    
    if device_version == "💻 Компьютер / Ноутбук":
        st.subheader("1. Информация о пользователе и ресурсе")
        col1, col2 = st.columns(2)
        with col1:
            user_name = st.text_input(
                "Ваше имя (укажите статус регистрации) *", 
                placeholder="Например: Иван Иванов (не зарегистрирован)"
            )
            target_website = st.text_input(
                "Адрес сайта, на который поступает жалоба *", 
                placeholder="Например: example.com"
            )
        with col2:
            moderator_address = st.text_input(
                "Куда отправить жалобу (ссылка на форму сайта или номер/контакт модератора) *", 
                placeholder="Например: support@example.com или +7 (999) 000-00-00"
            )

        st.subheader("2. Детали нарушения")
        col3, col4 = st.columns(2)
        with col3:
            report_category = st.selectbox(
                "Причина жалобы", 
                ["спам", "язык_вражды", "мошенничество", "преследование", "неприемлемый_контент"]
            )
            content_type = st.selectbox(
                "Тип неприемлемого контента", 
                ["текст", "изображение", "видео", "ссылка/профиль"]
            )
        with col4:
            bad_content_link = st.text_input(
                "Прямая ссылка на неприемлемый контент (эта ссылка пойдёт модератору) *", 
                placeholder="Например: https://example.com"
            )
            
        # НОВОЕ ОБЯЗАТЕЛЬНОЕ ПОЛЕ – ОПИСАНИЕ ПРОБЛЕМЫ
        problem_description = st.text_area(
            "Опишите вашу проблему (суть жалобы) *",
            placeholder="Кратко и чётко изложите, что именно нарушено...",
            height=100
        )
        
        # НЕОБЯЗАТЕЛЬНЫЙ КОММЕНТАРИЙ
        user_comment = st.text_area(
            "Дополнительный комментарий (необязательно)",
            placeholder="Если хотите добавить детали, напишите здесь...",
            height=80
        )
        
    else:
        st.subheader("📱 Мобильная форма")
        user_name = st.text_input("Ваше имя (укажите статус регистрации) *", placeholder="Имя и статус")
        target_website = st.text_input("Адрес сайта, на который поступает жалоба *", placeholder="Сайт-нарушитель")
        moderator_address = st.text_input("Куда отправить жалобу (ссылка / контакты) *", placeholder="Адрес модератора")
        
        report_category = st.selectbox(
            "Причина жалобы", 
            ["спам", "язык_вражды", "мошенничество", "преследование", "неприемлемый_контент"]
        )
        content_type = st.selectbox(
            "Тип неприемлемого контента", 
            ["текст", "изображение", "видео", "ссылка/профиль"]
        )
        
        bad_content_link = st.text_input("Прямая ссылка на неприемлемый контент *", placeholder="Ссылка на нарушение")
        
        problem_description = st.text_area(
            "Опишите вашу проблему (суть жалобы) *",
            placeholder="Кратко и чётко изложите суть нарушения...",
            height=100
        )
        
        user_comment = st.text_area(
            "Дополнительный комментарий (необязательно)",
            placeholder="Детали, если нужны..."
        )

    st.subheader("3. Экспертиза")
    toxicity_score = st.slider("Оценка критичности нарушения (для ИИ-сортировки)", min_value=0, max_value=100, value=50, step=1)

    submit_btn = st.form_submit_button("Зарегистрировать и отправить жалобу", use_container_width=True)

# Логика отправки
if submit_btn:
    if not target_website or not moderator_address or not bad_content_link or not user_name or not problem_description:
        st.error("Пожалуйста, заполните все поля, отмеченные красной звёздочкой `*`.")
    else:
        payload = {
            "user_name": user_name,
            "target_website": target_website,
            "moderator_address": moderator_address,
            "report_category": report_category,
            "content_type": content_type,
            "bad_content_link": bad_content_link,
            "problem_description": problem_description,
            "user_comment": user_comment,
            "toxicity_score": int(toxicity_score)
        }
        
        try:
            response = requests.post(BACKEND_URL, json=payload)
            if response.status_code == 200:
                result = response.json()
                st.success("Анализ и регистрация завершены успешно!")
                
                final_message = "Ваша жалоба зарегистрирована, отправляем модераторам сайта на который поступила жалоба."
                
                if result['ui_color'] == 'green':
                    st.info(f"⚡ Статус: {final_message}")
                elif result['ui_color'] == 'red':
                    st.error(f"🚨 Статус: {final_message}")
                else:
                    st.warning(f"⏳ Статус: {final_message}")
                    
                st.write(f"**Маршрут отправки:** [Данные пользователя: {user_name}] ➔ [Сайт: {target_website}] ➔ [Адрес модератора: {moderator_address}]")
            else:
                st.error(f"Ошибка сервера ИИ: {response.status_code}")
        except requests.exceptions.ConnectionError:
            st.error("Не удалось подключиться к ИИ-серверу. Пожалуйста, убедитесь, что первое окно PowerShell запущено.")