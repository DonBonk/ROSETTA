# realtime_translator_overlay/main.py

import sys
import threading
import time
from PySide6.QtWidgets import QApplication
from capture import capture_region
from ocr import ocr_text
from translate import translate_text
from ui import Overlay

class Worker(threading.Thread):
    def __init__(self, overlay):
        super().__init__(daemon=True)
        self.overlay = overlay

    def run(self):
        while True:
            # Use current overlay position/size for capture region
            geom = self.overlay.frameGeometry()
            bbox = (geom.x(), geom.y(), geom.x() + geom.width(), geom.y() + geom.height())
            image = capture_region(bbox)
            jp_text = ocr_text(image)
            if jp_text:
                en_text = translate_text(jp_text)
                self.overlay.update_text(en_text)
            time.sleep(0.1)

if __name__ == '__main__':
    app = QApplication(sys.argv)
    overlay = Overlay()
    overlay.show()

    worker = Worker(overlay)
    worker.start()

    sys.exit(app.exec_())