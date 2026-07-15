# ==================================================================================
# src/jAGQtFx/window/windowBase/__mainWindow.py
# ==================================================================================
from jAGFx.names import getRandomNames
from PySide6.QtCore import QObject, Qt
from PySide6.QtWidgets import (
    QBoxLayout,
    QFormLayout,
    QGridLayout,
    QLayout,
    QLayoutItem,
    QMainWindow,
    QStackedLayout,
    QWidget,
)

from ...invoker import Invoker

# ==================================================================================
from ...widgets import iComponent


# ==================================================================================
class MainWindow(QMainWindow, Invoker, iComponent):
    def __init__(self, name: str = None, frameless: bool = False, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if frameless:
            self.setWindowFlags(Qt.WindowType.FramelessWindowHint)

        self.setAttribute(Qt.WidgetAttribute.WA_StyledBackground)
        if name is None or name.strip() == "": name = getRandomNames(4, 8)
        self.Name = name

    def setupUI(self, layout: QBoxLayout = None) -> None:
        if self.InvokeRequired:
            return self.invoke(layout)

        if self.centralWidget() is None:
            self.setCentralWidget(QWidget())

        if layout is None:
            self.Layout = QBoxLayout(QBoxLayout.Direction.TopToBottom)
            self.ContentSpacing = 0
            self.ContentMargins = 0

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

        return self.centralWidget().layout()

    @Layout.setter
    def Layout(self, value: QBoxLayout):
        lOldLayout: QLayout
        if hasattr(self, "_layout"):
            lOldLayout = self._layout           

        else:
            lOldLayout = self.centralWidget().layout()

        lCentralLayout: QLayout = self.centralWidget().layout()
        if lOldLayout == lCentralLayout:
            self.centralWidget().setLayout(value)

        else:
            MainWindow._findReplace(lCentralLayout, lOldLayout, value)
            self._layout = value


    @staticmethod
    def _transferLayoutContents(_oldLayout: QLayoutItem, _newlayout: QBoxLayout):
        """
        Transfers all widgets and nested layouts from the old layout item's contents
        to the new layout, then deletes the old layout container.

        NOTE: This is designed for QBoxLayout family insertions.
        """

        lOldLayout: QLayout = _oldLayout.layout()
        if lOldLayout is None:
            # Should not happen if item_to_remove is the target layout item,
            # but handles safety for spacers/widgets just in case.
            return

        # Iterate through and transfer all items from the old layout
        while lOldLayout.count():
            item = lOldLayout.takeAt(0)

            if item.widget():
                # Item is a QWidget: add it to the new layout
                _newlayout.addWidget(item.widget(), item.widget().sizePolicy().horizontalStretch())

            elif item.layout():
                # Item is a nested QLayout: add it to the new layout
                # Since QLayouts don't have a stretch property directly, we need
                # to check if the new_layout is a QBoxLayout to pass the stretch.
                if isinstance(_newlayout, QBoxLayout):
                    _newlayout.addLayout(item.layout(), _newlayout.stretch(0))

                else:
                    _newlayout.addLayout(item.layout())

            elif item.spacerItem():
                _newlayout.addItem(item)

        if isinstance(lOldLayout, QObject):
            lOldLayout.deleteLater()

        del lOldLayout

    @staticmethod
    def _findReplace(_layout: QBoxLayout, _oldLayout: QLayout, _value) -> bool:
        if isinstance(_layout, (QGridLayout, QFormLayout, QStackedLayout)):
            warning("Can't handle QGridLayout, QFormLayout, QStackedLayout at the moment.")
            return False

        lTargetIndex: int = -1
        lNestedLayout: list[QBoxLayout] = []
        for i in range(_layout.count()):
            lLayoutItem: QLayout = _layout.itemAt(i).layout()
            if isinstance(lLayoutItem, QLayout):
                if lLayoutItem == _oldLayout:
                    lTargetIndex = i
                    break
                lNestedLayout.append(lLayoutItem)

        if lTargetIndex >= 0:
            lStretch: int = _layout.stretch(lTargetIndex)
            MainWindow._transferLayoutContents(_layout.takeAt(lTargetIndex), _value)

            _layout.insertLayout(lTargetIndex, _value, lStretch)
            return True

        else:
            for layout in lNestedLayout:
                if MainWindow._findReplace(layout, _value):
                    return True
            return False
