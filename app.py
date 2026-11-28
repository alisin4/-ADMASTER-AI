import os
import requests
import gradio as gr

API_KEY = os.getenv("ZAI_API_KEY")
API_URL = "https://api.z.ai/api/paas/v4/chat/completions"
MODEL = "glm-4.5-flash"


def create_ad(product, audience, style, platform, duration):

    if not API_KEY:
        return "### ❌ خطا\nکلید Z.AI در تنظیمات Render تنظیم نشده است."

    if not product or not product.strip():
        return "### ⚠️ لطفاً نام محصول یا شرکت را وارد کنید."

    prompt = f"""
تو مدیر خلاق تبلیغات، کارگردان فیلم، متخصص بازاریابی،
سناریونویس و متخصص موشن گرافیک هستی.

یک تبلیغ حرفه‌ای، خلاقانه و قابل اجرا تولید کن.

اطلاعات:
محصول یا شرکت: {product}
مخاطب هدف: {audience or "مخاطب عمومی"}
سبک: {style}
پلتفرم: {platform}
مدت: {duration}

خروجی را به زبان فارسی و با ساختار زیر ارائه کن:

1. ایده مرکزی تبلیغ
2. عنوان تبلیغ
3. هدف تبلیغ
4. سناریوی کامل
5. تقسیم‌بندی دقیق صحنه‌ها
6. برای هر صحنه:
   - مدت صحنه
   - توضیح تصویر
   - حرکت دوربین
   - حرکت سوژه
   - نورپردازی
   - متن روی تصویر
   - صدای محیط و افکت
7. متن کامل گوینده
8. موسیقی پیشنهادی
9. طراحی موشن گرافیک
10. پرامپت انگلیسی تولید تصویر هر صحنه
11. پرامپت انگلیسی تولید ویدیو هر صحنه
12. روش تدوین و انتقال بین صحنه‌ها
13. پیشنهاد رنگ و سبک بصری
14. CTA یا دعوت به اقدام

پرامپت‌های تصویر و ویدیو به زبان انگلیسی باشند.
سناریو کلیشه‌ای نباشد.
خروجی عملی و مناسب تولید واقعی باشد.
"""


    try:

        response = requests.post(
            API_URL,
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": MODEL,
                "messages": [
                    {
                        "role": "system",
                        "content": (
                            "You are a professional advertising "
                            "creative director and AI production expert."
                        )
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "temperature": 0.8,
                "max_tokens": 4000,
                "stream": False
            },
            timeout=(15, 90)
        )

        if response.status_code != 200:

            try:
                error_data = response.json()
                return (
                    "### ❌ خطای API\n\n"
                    + str(error_data)
                )

            except Exception:
                return (
                    "### ❌ خطای API\n\n"
                    + response.text[:1500]
                )

        data = response.json()

        if not data.get("choices"):
            return "### ❌ پاسخ API خالی است."

        result = data["choices"][0]["message"]["content"]

        if not result:
            return "### ❌ موتور AI پاسخ متنی تولید نکرد."

        return result

    except requests.exceptions.Timeout:
        return "### ⏳ زمان درخواست تمام شد. دوباره تلاش کنید."

    except requests.exceptions.ConnectionError:
        return "### ❌ اتصال به موتور AI برقرار نشد."

    except Exception as e:
        return f"### ❌ خطای غیرمنتظره\n\n{str(e)}"


with gr.Blocks(title="ADMASTER AI") as app:

    gr.Markdown("# 🎬 ADMASTER AI")
    gr.Markdown("### استودیوی هوشمند تولید تبلیغات")

    gr.Markdown(
        "محصول خود را معرفی کنید تا سناریوی تبلیغاتی "
        "حرفه‌ای برای شما تولید شود."
    )

    product = gr.Textbox(
        label="محصول یا شرکت",
        placeholder="نام محصول یا شرکت را وارد کنید"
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

    duration = gr.Dropdown(
        choices=[
            "15 ثانیه",
            "30 ثانیه",
            "45 ثانیه",
            "60 ثانیه",
            "90 ثانیه",
            "120 ثانیه"
        ],
        label="مدت تبلیغ",
        value="30 ثانیه"
    )

    button = gr.Button(
        "🚀 تولید تبلیغ",
        variant="primary"
    )

    output = gr.Markdown()

    button.click(
        fn=create_ad,
        inputs=[
            product,
            audience,
            style,
            platform,
            duration
        ],
        outputs=output,
        show_progress="full"
    )


app.queue()

app.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 10000))
)
