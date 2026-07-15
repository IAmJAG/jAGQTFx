# ==================================================================================
# src/jAGQtFx/widgets/__iComponent.py
# ==================================================================================
from PySide6.QtWidgets import QBoxLayout, QLayout

# ==================================================================================
from ..utilities import convertSquareSides


# ==================================================================================
class iComponent:
    @property
    def Name(self) -> str:
        return self.objectName()

    @Name.setter
    def Name(self, value: str):
        self.setObjectName(value)

    @property
    def Layout(self) -> QBoxLayout:
        if hasattr(self, "_layout"):
            return self._layout

        return self.layout()

    @Layout.setter
    def Layout(self, value: QBoxLayout):
        lOldLayout: QLayout
        if hasattr(self, "_layout"):
            lOldLayout = self._layout

        else:
            lOldLayout = self.layout()

        lLayout: QLayout = self.layout()
        if lOldLayout == lLayout:
            self.setLayout(value)

        else:
            self._layout = value

    @property
    def ContentSpacing(self):
        return self.Layout.spacing()

    @ContentSpacing.setter
    def ContentSpacing(self, value: int):
        self.Layout.setSpacing(value)

    @property
    def ContentMargins(self):
        return self.Layout.contentsMargins()

    @ContentMargins.setter
    def ContentMargins(self, value: int | tuple[int] | list[int]):
        self.Layout.setContentsMargins(*convertSquareSides(value)) 
