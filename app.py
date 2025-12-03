import streamlit as st
import google.generativeai as genai

# 1. إعداد الصفحة
st.set_page_config(
    page_title="Gemini Creative Studio",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. التنسيق (CSS بسيط لتحسين الشكل)
st.markdown("""
<style>
    .stButton>button {
        width: 100%;
        background-color: #0e76a8;
        color: white;
        border-radius: 10px;
        height: 50px;
    }
    .main-header {
        font-size: 40px;
        font-weight: bold;
        text-align: center;
        color: #333;
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

# 3. إعداد مفتاح API
# تأكد من وضع المفتاح في secrets أو هنا مؤقتاً للتجربة
try:
    api_key = st.secrets["GEMINI_API_KEY"]
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-pro')
except:
    st.error("⚠️ لم يتم العثور على مفتاح API. تأكد من إضافته في إعدادات Streamlit.")
    st.stop()

# --- القائمة الجانبية (للتنقل بين الأوضاع) ---
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/4712/4712035.png", width=80)
    st.title("استوديو الإبداع")
    st.write("---")
    mode = st.radio(
        "اختر الأداة:",
        ["🛠️ بناء البرومبت (Prompt Builder)", "🧝 صانع الشخصيات (Character Gen)"]
    )
    st.write("---")
    st.info("هذا التطبيق يستخدم Gemini Pro للمساعدة في صياغة الأفكار.")

# ==========================================
# الوضع الأول: بناء البرومبت
# ==========================================
if mode == "🛠️ بناء البرومبت (Prompt Builder)":
    st.markdown('<div class="main-header">🛠️ تحسين وبناء البرومبت</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("أدخل تفاصيل طلبك")
        with st.form("prompt_form"):
            role = st.text_input("الدور / الشخصية (Role)", placeholder="مثال: خبير تسويق، مبرمج بايثون...")
            task = st.text_area("المهمة (Task) *", placeholder="ما الذي تريد فعله بالضبط؟", height=100)
            context = st.text_area("السياق (Context)", placeholder="الجمهور المستهدف، معلومات إضافية...")
            
            c1, c2 = st.columns(2)
            with c1:
                tone = st.selectbox("النبرة (Tone)", ["احترافي", "ودود", "أكاديمي", "إبداعي", "فكاهي", "حازم"])
            with c2:
                format_output = st.selectbox("الصيغة (Format)", ["نص عادي", "جدول", "قائمة نقاط", "كود برمجي", "JSON"])
                
            constraints = st.text_input("محددات / ممنوعات", placeholder="لا تستخدم كلمات معقدة، اجعلها قصيرة...")
            
            submitted = st.form_submit_button("✨ تحسين البرومبت")

    with col2:
        if submitted and task:
            with st.spinner('جاري تحليل الطلب وصياغة برومبت احترافي...'):
                try:
                    # البرومبت الذي نرسله لـ Gemini لكي يقوم هو بتحسين طلب المستخدم
                    meta_prompt = f"""
                    تصرف كمهندس أوامر (Prompt Engineer) خبير.
                    مهمتك هي تحسين طلب المستخدم التالي ليصبح "برومبت" احترافي ومفصل للحصول على أفضل نتيجة من الذكاء الاصطناعي.
                    
                    بيانات المستخدم:
                    - الدور: {role}
                    - المهمة: {task}
                    - السياق: {context}
                    - النبرة: {tone}
                    - الصيغة المطلوبة: {format_output}
                    - المحددات: {constraints}

                    المطلوب منك:
                    1. اكتب البرومبت المحسن باللغة الإنجليزية (أو العربية حسب سياق المهمة) ليكون جاهزاً للنسخ.
                    2. اشرح لماذا قمت بهذه التحسينات باختصار.
                    """
                    
                    response = model.generate_content(meta_prompt)
                    
                    st.success("تم التحسين بنجاح!")
                    st.subheader("النتيجة:")
                    st.markdown("---")
                    st.markdown(response.text)
                    
                except Exception as e:
                    st.error(f"حدث خطأ: {e}")
        elif submitted and not task:
            st.warning("يرجى كتابة المهمة (Task) على الأقل.")
        else:
            st.info("النتيجة ستظهر هنا بعد الضغط على الزر.")
            # عرض مثال
            st.markdown("---")
            st.caption("مثال جاهز:")
            st.text("الدور: خبير تغذية\nالمهمة: عمل خطة وجبات لمدة أسبوع\nالسياق: لشخص نباتي يريد زيادة الوزن")

# ==========================================
# الوضع الثاني: صانع الشخصيات
# ==========================================
elif mode == "🧝 صانع الشخصيات (Character Gen)":
    st.markdown('<div class="main-header">🧝 صانع الشخصيات الخيالية</div>', unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("مواصفات الشخصية")
        with st.form("char_form"):
            name = st.text_input("اسم الشخصية (اختياري)")
            
            c1, c2 = st.columns(2)
            with c1:
                archetype = st.selectbox("النمط (Archetype)", ["البطل", "الشرير", "الحكيم", "المتمرد", "الساحر", "المحارب", "عاشق"])
            with c2:
                genre = st.selectbox("النوع / العالم (Genre)", ["خيال علمي", "فانتازيا", "رعب", "واقعي", "تاريخي", "سايبربانك"])
            
            traits = st.text_area("السمات الشخصية / الـ Vibe", placeholder="ذكي، انطوائي، يحب القهوة...")
            visual_style = st.text_input("النمط البصري", placeholder="مثال: Pixar style, Realistic, Anime...")
            
            submitted_char = st.form_submit_button("🎨 توليد الشخصية")

    with col2:
        if submitted_char:
            with st.spinner('جاري استحضار الشخصية من الخيال...'):
                try:
                    char_prompt = f"""
                    ابتكر ملفاً تعريفياً كاملاً ومفصلاً لشخصية خيالية بناءً على البيانات التالية:
                    - الاسم: {name if name else "اختر اسماً مناسباً"}
                    - النمط: {archetype}
                    - العالم/النوع: {genre}
                    - السمات: {traits}
                    
                    المخرجات المطلوبة:
                    1. الاسم واللقب.
                    2. القصة الخلفية (Backstory) مشوقة.
                    3. الدوافع والأهداف.
                    4. نقاط القوة والضعف.
                    5. وصف لمظهرها الخارجي (Prompt جاهز لتوليد الصورة بستايل {visual_style}).
                    """
                    
                    response = model.generate_content(char_prompt)
                    
                    st.success("تم ابتكار الشخصية!")
                    st.write(response.text)
                    
                except Exception as e:
                    st.error(f"حدث خطأ: {e}")
        else:
            st.info("أدخل صفات الشخصية واضغط توليد لرؤية ملف كامل.")
            st.image("https://cdn-icons-png.flaticon.com/512/1256/1256661.png", width=100, caption="مثال")