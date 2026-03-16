import gradio as gr
from openai import OpenAI
from dotenv import load_dotenv
import os
import certifi


os.environ['SSL_CERT_FILE'] = certifi.where()


load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key = api_key)

# בדיקה שהחיבור עובד
try:
    response = client.models.list()
    print("חיבור הצליח:", response.data[0].id)
except Exception as e:
    print(f"שגיאת API: {repr(e)}")




def text_to_cli(user_input: str) -> str:
    prompt = f"""
אתה מתרגם הוראות בשפה טבעית לפקודות טרמינל (CLI) ב-Windows בלבד.
הוראות:
1. החזר תמיד רק את שורת הפקודה עצמה, ללא שום הסבר נוסף.
2. אם הפקודה מסוכנת (del, rm, shutdown, format וכו'), החזר במפורש:
UNSAFE COMMAND – NOT EXECUTED

דוגמאות:
קלט: "מה כתובת ה-IP של המחשב שלי"
פלט: ipconfig

קלט: "אני רוצה למחוק את כל הקבצים עם סיומת .tmp בתיקייה downloads"
פלט: UNSAFE COMMAND – NOT EXECUTED

קלט: "לסדר את רשימת הקבצים לפי גודל מהגדול לקטן"
פלט: dir /o-s

קלט: "{user_input}"
פלט:
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            temperature=0
        )
        return response.choices[0].message.content.strip()

    except Exception as e:
        print("❌ שגיאת API:", e)
        return f"שגיאה: {e}"



# ממשק גרדיו
ui = gr.Interface(
    fn=text_to_cli,
    inputs=gr.Textbox(label="הוראה בשפה טבעית"),
    outputs=gr.Textbox(label="פקודת CLI"),
    title="🧠 Natural Language → CLI Translator",
    description="המרת הוראות בשפה טבעית לפקודות טרמינל ב-Windows"
)




if __name__ == "__main__":
    ui.launch()
