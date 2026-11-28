import os
import gradio as gr
import requests

API_KEY = os.getenv("ZAI_API_KEY")
API_URL = "https://api.z.ai/api/paas/v4/chat/completions"

def create_ad(product, audience, style, platform):
    if not API_KEY:
        return "خطا: API Key تنظیم نشده است."

    prompt = f"""
    تو یک متخصص حرفه‌ای تبلیغات، سناریونویسی، فیلمسازی،
    موشن گرافیک و بازاریابی هستی.

    برای محصول یا شرکت زیر یک تبلیغ حرفه‌ای بساز:

    محصول/شرکت: {product}
    مخاطب: {audience}
    سبک: {style}
    پلتفرم: {platform}

    خروجی باید شامل موارد زیر باشد:
    1. ایده خلاقانه
    2. عنوان تبلیغ
    3. سناریوی کامل
    4. تقسیم‌بندی صحنه‌ها
    5. توضیح تصویر هر صحنه
    6. حرکت دوربین
    7. متن گوینده
    8. موسیقی و افکت صوتی
    9. متن روی تصویر
    10. پرامپت انگلیسی تولید تصویر
    11. پرامپت انگلیسی تولید ویدیو
    12. پیشنهاد موشن گرافیک
    13. CTA یا دعوت به اقدام

    پاسخ حرفه‌ای، خلاقانه و قابل اجرا باشد.
    """

    try:
        response = requests.post(
            API_URL,
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "glm-4.5-flash",
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "temperature": 0.8
            },
            timeout=120
        )

        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]

    except Exception as e:
        return f"خطا در اتصال به موتور AI:\n{str(e)}"


with gr.Blocks(title="ADMASTER AI") as app:

    gr.Markdown("# 🎬 ADMASTER AI")
    gr.Markdown("### استودیوی هوشمند تولید تبلیغات")

    product = gr.Textbox(
        label="محصول یا شرکت",
        placeholder="مثلاً شرکت تولید قالین ایلمک دشت"
    )

    audience = gr.Textbox(
        label="مخاطب هدف",
        placeholder="مثلاً مشتریان داخلی و خارجی"
    )

    style = gr.Dropdown(
        choices=[
            "سینمایی",
            "واقع‌گرایانه",
            "احساسی",
            "لوکس",
            "مدرن",
            "طنز",
            "مستند",
            "خلاقانه"
        ],
        label="سبک تبلیغ",
        value="سینمایی"
    )

    platform = gr.Dropdown(
        choices=[
            "Instagram Reels",
            "YouTube Shorts",
            "TikTok",
            "Facebook",
            "تبلیغ تلویزیونی"
        ],
        label="پلتفرم",
        value="Instagram Reels"
    )

    button = gr.Button("🚀 تولید تبلیغ", variant="primary")

    output = gr.Markdown(label="خروجی تبلیغ")

    button.click(
        fn=create_ad,
        inputs=[product, audience, style, platform],
        outputs=output
    )

app.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 10000))
)
