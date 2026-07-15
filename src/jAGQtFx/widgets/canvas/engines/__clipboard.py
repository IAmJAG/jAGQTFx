# ==================================================================================
# src/jAGQtFx/widgets/canvas/engines/__clipboard.py
# ==================================================================================
from PySide6.QtGui import QPen

# ==================================================================================
from ....contracts.widgets import iCanvas
from ..__canvasBoundingBox import CanvasBoundingBox as BoundingBox


# ==================================================================================
class ClipboardEngine:
    def __init__(self, canvas: iCanvas):
        self._canvas: iCanvas = canvas
    
    @property
    def canvas(self) -> iCanvas:
        return self._canvas
    
    def delete(self, box: BoundingBox):
        if box in self.canvas.boundingBoxes:
            self.canvas._boundingBoxEngine.remove(box)

    def deleteSelected(self):
        for box in list(self.canvas.selectedBoxes): 
            self.delete(box)

        self.canvas.selectedBoxes.clear()
        self.canvas.update()

    def copySelected(self):
        if not self.canvas.selectedBoxes:
            return
        
        self.canvas.clipboardBoxes.clear()
        for box in self.canvas.selectedBoxes:
            copied_box = BoundingBox(left=box.left, top=box.top, width=box.width, height=box.height)
            copied_box.Pen = QPen(box.Pen)
            self.canvas.clipboardBoxes.append(copied_box)

    def pasteSelected(self):
        if not self.canvas.clipboardBoxes:
            return
        if not self.canvas.image or self.canvas.image.isNull():
            return

        self.canvas.selectedBoxes.clear()
        offset = 15
        for target in self.canvas.clipboardBoxes:
            new_left = min(target.left + offset, max(0, self.canvas.image.width() - target.width))
            new_top = min(target.top + offset, max(0, self.canvas.image.height() - target.height))
            pasted_box = BoundingBox(left=new_left, top=new_top, width=target.width, height=target.height)
            pasted_box.Pen = QPen(target.Pen)
            self.canvas._boundingBoxEngine.add(pasted_box, isSelected=True)
            self.canvas.selectedBoxes.append(pasted_box)
        self.canvas.update()
