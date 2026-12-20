import ollama
from config import system_prompt, MODEL, options, logging
from time import sleep

def ai(text, image_path):
    try:
        response = ollama.chat(
            model=MODEL,
            messages=[
                {"role": "system",
                 "content": system_prompt
                },
                {
                    "role": "user",
                    "content": text,
                    "images": image_path,
                },
            ],
            options=options,
        )

        res = response["message"]["content"]

        logging.debug(f"ИИшка выдала результат: {response["message"]["content"]}")

        return res

    except Exception:
        logging.exception(f"ИИшка выдала ошибку")
        return "Error"

def ai_analys(text, image_path):
    cikl = 0
    while cikl != 3:
        if type(image_path) is list:
            image_path = image_path[:6-cikl]

        res = ai(text, image_path)

        if res == "Error":
            cikl += 1
            sleep(3)
        else:
            break

    return res