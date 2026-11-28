import os
import requests
import gradio as gr
import logging

logging.basicConfig(level=logging.INFO)

API_KEY = os.getenv("ZAI_API_KEY")
API_URL = "https://api.z.ai/api/paas/v4/chat/completions"
MODEL = "glm-4.5-flash"


def create_ad(product, audience, style, platform, duration):

    logging.info("ADMASTER: Request received")

    if not API_KEY:
        return "❌ ZAI_API_KEY در Render تنظیم نشده است."

    if not product or not product.strip():
        return "⚠️ لطفاً نام محصول را وارد کنید."

    prompt = f"""
تو مدیر خلاق تبلیغات، کارگردان، سناریونویس،
متخصص فیلمسازی و موشن گرافیک هستی.

برای اطلاعات زیر یک تبلیغ حرفه‌ای تولید کن:

محصول: {product}
مخاطب: {audience or "عموم مردم"}
سبک: {style}
پلتفرم: {platform}
مدت: {duration}

خروجی به زبان فارسی باشد و شامل:

1. ایده اصلی
2. عنوان تبلیغ
3. سناریوی کامل
4. تقسیم‌بندی صحنه‌ها
5. زمان هر صحنه
6. توضیح تصویری هر صحنه
7. حرکت دوربین
8. حرکت سوژه
9. نورپردازی
10. متن گوینده
11. موسیقی و افکت
12. متن روی تصویر
13. موشن گرافیک
14. پرامپت انگلیسی تصویر
15. پرامپت انگلیسی ویدیو
16. تدوین
17. CTA

سناریو خلاقانه، حرفه‌ای و قابل اجرا باشد.
"""

    try:

        logging.info("ADMASTER: Connecting to Z.AI")

        response = requests.post(
            API_URL,
            headers={
                "Authorization": "Bearer " + API_KEY,
                "Content-Type": "application/json"
            },
            json={
                "model": MODEL,
                "messages": [
                    {
                        "role": "system",
                        "content": (
                            "You are a professional advertising "
                            "creative director."
                        }
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "temperature": 0.7,
                "max_tokens": 2000,
                "stream": False
            },
            timeout=60
        )

        logging.info(
            "ADMASTER: HTTP STATUS %s",
            response.status_code
        )

        if response.status_code != 200:

            error_text = response.text[:2000]

            logging.error(
                "ADMASTER API ERROR: %s",
                error_text
            )

            return (
                "## ❌ خطای API\n\n"
                f"HTTP: {response.status_code}\n\n"
                f"```text\n{error_text}\n```"
            )

        data = response.json()

        content = (
            data.get("choices", [{}])[0]
            .get("message", {})
            .get("content")
        )

        if not content:

            logging.error("ADMASTER: Empty response")

            return "❌ پاسخ متنی از موتور AI دریافت نشد."

        logging.info("ADMASTER: Generation successful")

        return content

    except requests.exceptions.Timeout:

        logging.exception("ADMASTER: TIMEOUT")

        return (
            "⏳ زمان اتصال به موتور AI تمام شد. "
            "لطفاً بعداً دوباره امتحان کنید."
        )

    except requests.exceptions.ConnectionError:

        logging.exception("ADMASTER: CONNECTION ERROR")

        return (
            "❌ اتصال به سرور Z.AI برقرار نشد. "
            "Logs را بررسی کنید."
        )

    except Exception:

        logging.exception("ADMASTER: UNKNOWN ERROR")

        return (
            "❌ خطای داخلی رخ داد. "
            "جزئیات در Logs ثبت شده است."
        )


with gr.Blocks(title="ADMASTER AI") as app:

    gr.Markdown("# 🎬 ADMASTER AI")

    gr.Markdown(
        "### استودیوی هوشمند تولید تبلیغات"
    )

    product = gr.Textbox(
        label="محصول یا شرکت",
        placeholder="نام محصول یا شرکت"
    )

    audience = gr.Textbox(
        label="مخاطب هدف",
        placeholder="مخاطبان تبلیغ"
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
        label="سبک",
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
        create_ad,
        inputs=[
            product,
            audience,
            style,
            platform,
            duration
        ],
        outputs=output
    )


app.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 10000))
)
