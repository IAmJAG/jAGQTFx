# ==================================================================================
# src/jAGQtFx/widgets/canvas/engines/__mutation.py
# ==================================================================================
from PySide6.QtCore import QPoint, Qt
from PySide6.QtGui import QKeyEvent

# ==================================================================================
from ....contracts.widgets.__canvas import iCanvas


# ==================================================================================
class MutationEngine:
    def __init__(self, canvas: iCanvas):
        self._canvas = canvas

    @property
    def canvas(self) -> iCanvas:
        return self._canvas

    def moveOrResizeSelectedBoxes(self, event: QKeyEvent, lHasCtrl: bool, lHasShift: bool) -> bool:
        if event.key() not in [Qt.Key.Key_Left, Qt.Key.Key_Right, Qt.Key.Key_Up, Qt.Key.Key_Down]:
            return False

        if not self.canvas.selectedBoxes:
            return False

        step = 10 if lHasShift else 1
        dx, dy = 0, 0
        if event.key() == Qt.Key.Key_Left:
            dx = -step
        elif event.key() == Qt.Key.Key_Right:
            dx = step
        elif event.key() == Qt.Key.Key_Up:
            dy = -step
        elif event.key() == Qt.Key.Key_Down:
            dy = step

        if lHasCtrl:
            for box in self.canvas.selectedBoxes:
                new_w = max(5, box.width + dx)
                new_h = max(5, box.height + dy)
                if box.left + new_w <= self.canvas.image.width():
                    box.width = new_w
                if box.top + new_h <= self.canvas.image.height():
                    box.height = new_h
                self.canvas._boundingBoxEngine.update(box)
        else:
            for box in self.canvas.selectedBoxes:
                new_l = max(0, min(self.canvas.image.width() - box.width, box.left + dx))
                new_top = max(0, min(self.canvas.image.height() - box.height, box.top + dy))
                box.left = new_l
                box.top = new_top
                self.canvas._boundingBoxEngine.update(box)

        self.canvas.update()
        return True

    def bringToFront(self, idx: int):
        if idx < len(self.canvas.boundingBoxes):
            box = self.canvas.boundingBoxes[idx]
            self.canvas._boundingBoxEngine.remove(box)
            self.canvas._boundingBoxEngine.add(box)

    def sendToBack(self, idx: int):
        if idx < len(self.canvas.boundingBoxes):
            box = self.canvas.boundingBoxes[idx]
            self.canvas._boundingBoxEngine.remove(box)
            # Insert at beginning by temporarily clearing and re-adding
            boxes = list(self.canvas._boundingBoxEngine._boxes.values())
            self.canvas._boundingBoxEngine._boxes.clear()
            self.canvas._boundingBoxEngine._selectedBoxes.clear()
            self.canvas._boundingBoxEngine.add(box)
            for b in boxes:
                if b != box:
                    self.canvas._boundingBoxEngine.add(b)

    def stepForward(self, idx: int):
        if idx < len(self.canvas.boundingBoxes) - 1:
            box = self.canvas.boundingBoxes[idx]
            next_box = self.canvas.boundingBoxes[idx + 1]
            self.canvas._boundingBoxEngine.remove(box)
            self.canvas._boundingBoxEngine.remove(next_box)
            self.canvas._boundingBoxEngine.add(next_box)
            self.canvas._boundingBoxEngine.add(box)

    def stepBackward(self, idx: int):
        if idx > 0 and idx < len(self.canvas.boundingBoxes):
            box = self.canvas.boundingBoxes[idx]
            prev_box = self.canvas.boundingBoxes[idx - 1]
            self.canvas._boundingBoxEngine.remove(box)
            self.canvas._boundingBoxEngine.remove(prev_box)
            self.canvas._boundingBoxEngine.add(box)
            self.canvas._boundingBoxEngine.add(prev_box)
