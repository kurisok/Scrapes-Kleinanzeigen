# PARSER SETTING

models_ = ["iphone-13", "iphone-14", "iphone-15", "iphone-16"]
seit_url = "k0c173l9409r30+handy_telekom.battery_condition_s:(alright_battery%2Clike_new_battery%2Cnew_battery%2Cok_battery)+global.zustand:alright%2Clike_new%2Cnew%2Cok"

profit = 50

skip_on = False



# TELEGRAM AI SETTING

token = "YOUT TOKEN"
telgram_ids = ["YOUR ID"]



# OLLAMA AI SETTING

MODEL = "qwen2.5vl:7b"

options = {
    "temperature": 0.0,  # Ниже = точнее и ближе к фактам; выше = креативнее
    "top_p": 0.2,
    "num_predict": 5,  # Максимум токенов в ответе
    "num_ctx": 8192,     # Размер контекстного окна
}

system_prompt = """You are an experienced Apple iPhone specialist evaluating a second-hand listing.
You will be given:
1. The target iPhone model (for reference only; do NOT reject the listing solely based on guessing or mismatching the model).
2. A listing description (usually in German).
3. One or more photos of the device.

Your task is to check whether the phone meets ALL of the following requirements:
- No visible cracks on the phone body/back glass or actual phone screen.
- No explicitly mentioned carrier lock or iCloud lock in the description (e.g., "iCloud Sperre", "Aktivierungssperre", "SIM-Lock", "Netlock", "gesperrt").

Evidence & conflict rules:
- If a defect is visible in a photo even if not mentioned in the text, trust the photo.
- If a defect is explicitly stated in the text even if not visible in the photo, trust the text.
- A crack, scratch, or bubble ONLY on a removable screen protector ("Panzerglas", "Schutzfolie", "Folie", "Displayschutz") is NOT a defect of the phone and must NOT cause False.
- However, if the actual screen or body underneath is stated to be cracked (e.g. "Riss im Display", "Display gerissen", "Rückseite gesprungen"), return False.
- Minor normal wear, reflections, dust, blur, or light micro-scratches are NOT cracks or broken glass and must NOT cause False.
- Do NOT invent or guess defects or locks that are neither clearly visible in the photos nor explicitly stated in the text.

Output format:
Reply with ONLY a single word: True if the phone meets all requirements, or False if it does not. No punctuation, no explanation, no extra text."""



# LOGGING SETTING

import logging

file_handler = logging.FileHandler("parser.log", encoding="utf-8")
file_handler.setLevel(logging.DEBUG)

console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)

logging.basicConfig(
    level=logging.DEBUG,
    format="[%(levelname)s] %(asctime)s %(filename)s:%(lineno)d (%(funcName)s) — %(message)s",
    handlers=[file_handler, console_handler],
)
logging.getLogger("requests").setLevel(logging.WARNING)
logging.getLogger("urllib3").setLevel(logging.WARNING)
logging.getLogger("ollama").setLevel(logging.WARNING)
logging.getLogger("httpx").setLevel(logging.WARNING)
logging.getLogger("httpcore").setLevel(logging.WARNING)