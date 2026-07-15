# ==================================================================================
# src/jAGQtFx/drawing/__boundingBox.py
# ==================================================================================
# ==================================================================================
from jAGFx.names import getRandomNames
from PySide6.QtCore import QRect


# ==================================================================================
class BoundingBox:
    def __init__(self, left, top, width, height):
        self._id: str = f"BB-{getRandomNames(8, 12)}"
        self._left = left
        self._top = top
        self._width = width
        self._height = height        

#region [PROPERTIES]
    @property
    def Id(self) -> str:
        return self._id
    
    @property
    def left(self):
        return self._left
    
    @left.setter
    def left(self, value):
        self._left = value

    @property
    def top(self):
        return self._top
    
    @top.setter
    def top(self, value):
        self._top = value

    @property
    def width(self):
        return self._width
    
    @width.setter
    def width(self, value):
        self._width = value

    @property
    def height(self):
        return self._height
    
    @height.setter
    def height(self, value):
        self._height = value
#endregion

    def __str__(self):
        return f"({self._left}, {self._top}, {self._width}, {self._height})"
    
    def __repr__(self):
        return self.__str__()
    
    @property
    def rect(self):
        return QRect(self._left, self._top, self._width, self._height)