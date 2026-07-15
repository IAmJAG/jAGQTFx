# ==================================================================================
# src/jAGQtFx/contracts/widgets/__canvas.py
# ==================================================================================
from PySide6.QtCore import QPoint, Qt
from PySide6.QtGui import QColor, QImage, QMouseEvent, QPen, QPixmap

# ==================================================================================
from torch import Tensor

# ==================================================================================
from .__canvasBoundingBox import iCanvasBoundingBox as BoundingBox
from .__image import iImage


# ==================================================================================
class iCanvas(iImage):
    def __init__(self): ...

# region [PROPERTIES]
    @property
    def drawPen(self) -> QPen: ...

    @drawPen.setter
    def drawPen(self, pen: QPen): ...

    @property
    def overlayColor(self) -> QColor: ...

    @property
    def multiSelectPen(self) -> QPen: ...

    @multiSelectPen.setter
    def multiSelectPen(self, pen: QPen): ...

    @property
    def multiSelectOverlayColor(self) -> QColor: ...

    @property
    def zoom(self) -> float: ...

    @zoom.setter
    def zoom(self, value: float): ...

    @property
    def offset(self) -> QPoint: ...

    @offset.setter
    def offset(self, value: QPoint): ...

    @property
    def image(self) -> QPixmap: ...

    @image.setter
    def image(self, value: QPixmap | QImage | str | Tensor | None): ...

    @property
    def boundingBoxes(self) -> list[BoundingBox]: ...

    @property
    def selectedBoxes(self) -> list[BoundingBox]: ...

    @property
    def clipboardBoxes(self) -> list[BoundingBox]: ...

    @property
    def keyModifiers(self) -> Qt.KeyboardModifier: ...

    @property
    def selectionStart(self) -> QPoint | None: ...

    @property
    def selectionEnd(self) -> QPoint | None: ...

    @property
    def isMultiSelecting(self) -> bool: ...
    
    @property
    def isSelecting(self) -> bool: ...

# endregion

    def update(self): ...