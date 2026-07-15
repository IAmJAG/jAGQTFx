# ==================================================================================
# src/jAGQtFx/widgets/canvas/__canvasBoundingBox.py
# ==================================================================================
from PySide6.QtCore import QPoint, QRect, Qt
from PySide6.QtGui import QColor, QPainter, QPen

# ==================================================================================
from ...drawing.__boundingBox import BoundingBox


# ==================================================================================
class iCanvasBoundingBox(BoundingBox):
    def __init__(self, left, top, width, height): ...

    # region [PROPERTIES]
    @property
    def Pen(self) -> QPen: ...

    @Pen.setter
    def Pen(self, pen: QPen): ...

    @property
    def color(self) -> QColor: ...

    @color.setter
    def color(self, color: QColor): ...

    @property
    def style(self) -> Qt.PenStyle: ...

    @style.setter
    def style(self, style: Qt.PenStyle): ...

    # endregion

    def isDeleteHit(self, pos: QPoint, topLeft: QPoint, hasAlt: bool) -> bool: ...
    
    def isCopyHit(self, pos: QPoint, topLeft: QPoint, hasAlt: bool) -> bool: ...

    def draw(self, painter: QPainter, rect: QRect, idx: int, modifiers: Qt.KeyboardModifier = Qt.KeyboardModifier.NoModifier): ...
    
