# translate.py
# ------------
# Translation module using googletrans
# googletrans docs: https://pypi.org/project/googletrans/ (turn0search2)

import asyncio
from googletrans import Translator

translator = Translator()

def translate_text(text, src='ja', dest='en'):
    """
    Synchronously translate text by running async translate().
    :param text: str
    :return: translated text (str)
    """
    try:
        # translator.translate is a coroutine; run it to completion
        coro = translator.translate(text, src=src, dest=dest)
        result = asyncio.run(coro)
        return result.text
    except Exception:
        return ''