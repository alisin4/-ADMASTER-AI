import gradio as gr

CSS = """
body {direction: rtl;}
.gradio-container {max-width: 1200px !important; margin: auto;}
"""

def generate_ad(product, audience, platform, style, details):
    if not product.strip():
        return "لطفاً نام محصول یا خدمات را وارد کنید."

    return f"""
# طرح تبلیغاتی

**محصول:** {product}

**مخاطب:** {audience}

**پلتفرم:** {platform}

**سبک:** {style}

**توضیحات:** {details}

---

## ایده تبلیغاتی

یک تبلیغ حرفه‌ای برای {product} طراحی کنید که با سبک {style}،
برای مخاطب {audience} مناسب باشد و در {platform} منتشر شود.

## پیشنهاد ساخت

- شروع جذاب (Hook)
- معرفی محصول
- نمایش مزیت اصلی
- ایجاد احساس یا نیاز
- پایان و دعوت به اقدام (CTA)

## مرحله بعد

این طرح آماده توسعه به سناریوی ویدیویی، تصویر، صدا و موشن‌گرافیک است.
"""

with gr.Blocks(css=CSS, theme=gr.themes.Soft()) as demo:

    gr.Markdown("""
    # 🎬 ADMASTER AI
    ### استودیوی هوشمند تولید تبلیغات
    ---
    """)

    with gr.Tab("🎯 ساخت تبلیغ"):

        product = gr.Textbox(label="نام محصول یا شرکت")

        audience = gr.Dropdown(
            ["عموم مردم", "جوانان", "مشتریان لوکس", "مشتریان تجاری"],
            label="مخاطب هدف",
            value="عموم مردم"
        )

        platform = gr.Dropdown(
            ["Instagram", "TikTok", "YouTube", "Facebook", "همه پلتفرم‌ها"],
            label="محل انتشار",
            value="Instagram"
        )

        style = gr.Dropdown(
            ["سینمایی", "لوکس", "احساسی", "مینیمال", "سه‌بعدی", "تجاری"],
            label="سبک تبلیغ",
            value="سینمایی"
        )

        details = gr.Textbox(
            label="توضیحات اضافی",
            placeholder="ویژگی محصول، رنگ، قیمت، داستان یا هر اطلاعات دیگر...",
            lines=4
        )

        button = gr.Button("🚀 طراحی طرح تبلیغاتی", variant="primary")

        output = gr.Markdown()

        button.click(
            generate_ad,
            inputs=[product, audience, platform, style, details],
            outputs=output
        )

    with gr.Tab("🎥 استودیو"):

        gr.Markdown("""
        ### بخش‌های استودیو

        - ✍️ سناریونویسی
        - 🖼️ طراحی تصویر
        - 🎞️ تولید ویدیو
        - 🎭 موشن‌گرافیک
        - 🎙️ گویندگی
        - 📱 تولید محتوای شبکه‌های اجتماعی

        **این بخش‌ها در مراحل بعدی توسعه داده می‌شوند.**
        """)

    with gr.Tab("🤖 مدیریت"):

        gr.Markdown("""
        ### ADMASTER AI

        نسخه: 0.1

        وضعیت: نسخه اولیه

        سیستم: Personal AI Advertising Studio
        """)

demo.launch()
