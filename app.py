import os
import gradio as gr

CSS = """
.gradio-container {
    max-width: 1100px !important;
    margin: auto !important;
}
"""

def create_ad(product, audience, platform, style, duration, details):

    if not product.strip():
        return "نام محصول یا شرکت را وارد کنید."

    result = f"""
# 🎬 طرح تبلیغاتی ADMASTER AI

### مشخصات پروژه
- **محصول:** {product}
- **مخاطب:** {audience}
- **پلتفرم:** {platform}
- **سبک:** {style}
- **مدت:** {duration} ثانیه

---

## 🎯 ایده تبلیغاتی

یک تبلیغ {style} برای {product} طراحی شود.
مخاطب هدف {audience} است و تبلیغ برای {platform} آماده می‌شود.

### 📝 سناریو
{details if details.strip() else "سناریو باید بر اساس ویژگی‌های محصول و مخاطب طراحی شود."}

---

## 🎞️ ساختار ویدیو

**صحنه اول — Hook**
یک شروع جذاب برای جلب توجه مخاطب.

**صحنه دوم — معرفی**
معرفی محصول و نمایش ویژگی‌های اصلی.

**صحنه سوم — نمایش**
نمایش محصول در یک فضای حرفه‌ای.

**صحنه چهارم — ایجاد احساس**
ایجاد ارتباط احساسی با مخاطب.

**صحنه پنجم — CTA**
دعوت مخاطب به خرید، تماس یا دنبال‌کردن صفحه.

---

## 🎨 دستور طراحی

- سبک بصری: {style}
- پلتفرم: {platform}
- مخاطب: {audience}
- محصول: {product}

---

## 🤖 وضعیت موتورهای تولید

- سناریو: طرح اولیه آماده
- تصویر: نیازمند اتصال موتور تصویر
- ویدیو: نیازمند اتصال موتور ویدیو
- موشن‌گرافیک: نیازمند موتور پردازش
- صدا: نیازمند اتصال موتور گویندگی
- تدوین: نیازمند موتور ترکیب ویدیو

**این نسخه فعلاً طرح تبلیغاتی تولید می‌کند، نه فایل ویدیویی نهایی.**
"""

    return result


with gr.Blocks(theme=gr.themes.Soft(), css=CSS) as demo:

    gr.Markdown("""
    # 🎬 ADMASTER AI
    ### Personal AI Advertising Studio
    **استودیوی هوشمند تولید تبلیغات**
    """)

    with gr.Tab("🎯 پروژه تبلیغاتی"):

        product = gr.Textbox(
            label="نام محصول یا شرکت",
            placeholder="نام محصول..."
        )

        audience = gr.Dropdown(
            ["عموم مردم", "جوانان", "مشتریان لوکس",
             "مشتریان تجاری", "مخاطبان خاص"],
            label="مخاطب هدف",
            value="عموم مردم"
        )

        platform = gr.Dropdown(
            ["Instagram Reels", "TikTok", "YouTube Shorts",
             "YouTube", "Facebook", "همه پلتفرم‌ها"],
            label="پلتفرم",
            value="Instagram Reels"
        )

        style = gr.Dropdown(
            ["سینمایی", "لوکس", "احساسی",
             "سه‌بعدی", "واقع‌گرایانه", "تجاری", "مینیمال"],
            label="سبک تبلیغ",
            value="سینمایی"
        )

        duration = gr.Dropdown(
            ["15", "30", "45", "60", "90"],
            label="مدت ویدیو (ثانیه)",
            value="30"
        )

        details = gr.Textbox(
            label="اطلاعات و ویژگی‌های محصول",
            placeholder="ویژگی‌ها، قیمت، داستان، رنگ، کیفیت و جزئیات...",
            lines=5
        )

        button = gr.Button(
            "🚀 طراحی تبلیغ",
            variant="primary"
        )

        output = gr.Markdown()

        button.click(
            fn=create_ad,
            inputs=[product, audience, platform, style, duration, details],
            outputs=output
        )

    with gr.Tab("🎥 استودیو تولید"):

        gr.Markdown("""
        ## استودیوی تولید

        ### موتورهای پروژه

        - ✍️ سناریونویسی
        - 🖼️ تولید تصاویر
        - 🎞️ تولید ویدیو
        - 🎭 موشن‌گرافیک
        - 🎙️ گویندگی
        - ✂️ تدوین
        - 📱 تولید محتوای شبکه‌های اجتماعی

        موتورهای تولید در مراحل بعدی به سیستم متصل می‌شوند.
        """)

    with gr.Tab("🤖 مدیریت سیستم"):

        gr.Markdown("""
        ## ADMASTER AI

        **Version:** 0.2

        **System:** Personal Advertising Studio

        **Hosting:** Render

        **Architecture:** Lightweight Web Controller

        **Status:** Development
        """)

port = int(os.environ.get("PORT", 10000))

demo.launch(
    server_name="0.0.0.0",
    server_port=port
)
