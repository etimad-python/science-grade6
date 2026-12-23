import streamlit as st
import random
from unit1_data import unit1_questions as unit1
from unit2_data import unit2_questions as unit2

st.title("🔬 منصة اختبارات العلوم - الصف السادس الابتدائي (الترم الأول)")

# --- اختيار وضع الدخول (تجربة مجانية أو مشترك) ---
VALID_CODES = st.secrets["valid_codes"]

mode = st.radio(
    "اختر طريقة الدخول:",
    ["🎁 تجربة مجانية (3 أسئلة)", "🔐 دخول المشتركين (كود التفعيل)"],
    horizontal=True
)

if mode == "🔐 دخول المشتركين (كود التفعيل)":
    entered_code = st.text_input("أدخل كود التفعيل الخاص بك:", type="password").strip()
    if entered_code not in VALID_CODES:
        st.warning("⚠️ كود التفعيل غير صحيح. للحصول على كود اشتراك خاص بك تواصل مع أ/ اعتماد عبر واتساب: 01227125491")
        st.stop()
    
    st.success(f"أهلاً بك يا {VALID_CODES[entered_code]}! تم تفعيل اشتراكك بنجاح ✅")
    is_demo = False
else:
    st.info("💡 أنت الآن في وضع التجربة المجانية (3 أسئلة فقط). لفتح جميع الوحدات والامتحانات الشاملة تواصل عبر واتساب: 01227125491")
    is_demo = True
# --------------------------------------------------

student_name = st.text_input("اكتب اسمك الثلاثي هنا:")

if is_demo:
    selected_unit = "عينة مجانية - القسم الأول"
    current_pool = unit1[:3]
    num = 3
else:
    units_map = {
        "القسم الأول: الاحتراق والتنفس والهضم والدورة الدموية والإخراج": unit1,
        "القسم الثاني: البناء الضوئي والسلاسل الغذائية والمحاليل": unit2,
        "🌟 امتحان شامل على منهج الترم الأول بالكامل": unit1 + unit2
    }
    selected_unit = st.selectbox("اختر القسم الدراسي:", list(units_map.keys()))
    current_pool = units_map[selected_unit]
    num = st.selectbox("اختر عدد أسئلة الاختبار:", [10, 20, 30, 50])

if (
    st.button("🔄 بدء / تجديد الاختبار")
    or st.session_state.get("last_unit") != selected_unit
    or st.session_state.get("last_num") != num
    or st.session_state.get("last_mode") != mode
):
    st.session_state.quiz = random.sample(current_pool, min(num, len(current_pool)))
    st.session_state.last_unit = selected_unit
    st.session_state.last_num = num
    st.session_state.last_mode = mode

with st.form("science_exam"):
    user_answers = []
    for index, item in enumerate(st.session_state.quiz):
        st.subheader(f"سؤال {index + 1} ({item['topic']})")
        choice = st.radio(item["q"], item["options"], index=None, key=f"q_{index}")
        user_answers.append(choice)
        st.divider()

    submitted = st.form_submit_button("✅ تسليم الإجابات وعرض النتيجة")

if submitted:
    score = 0
    for index, item in enumerate(st.session_state.quiz):
        if user_answers[index] == item["answer"]:
            score += 1
            st.success(f"سؤال {index + 1}: إجابة صحيحة! 👏")
        else:
            st.error(f"سؤال {index + 1}: خاطئة. الإجابة الصحيحة: {item['answer']}")

    name_display = student_name if student_name.strip() else (VALID_CODES.get(entered_code, "بطل العلوم") if not is_demo else "بطل العلوم")
    st.metric(f"🏆 نتيجة الطالب: {name_display}", f"{score} / {len(st.session_state.quiz)}")

    if is_demo:
        st.warning("🌟 أعجبتك التجربة؟ اشترك الآن لفتح بنك الأسئلة الكامل (200 سؤال + امتحانات شاملة) عبر واتساب: 01227125491")