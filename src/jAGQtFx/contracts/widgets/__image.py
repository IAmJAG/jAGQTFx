# ==================================================================================
# src/jAGQtFx/contracts/widgets/__image.py
# ==================================================================================
import os

# ==================================================================================
from PySide6.QtCore import QPoint
from PySide6.QtGui import QColor, QImage, QPixmap

# ==================================================================================
from torch import Tensor


# ==================================================================================
class iImage:    
    def __init__(self, bg: str | QColor = "lightgray", *args, **kwargs) -> None: ...

    def setBackgroundColor(self, colorName: str): ...

    def setupUI(self): ...

    # region PROPERTIES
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

# endregion
