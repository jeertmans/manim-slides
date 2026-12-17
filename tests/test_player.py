from pytestqt.qtbot import QtBot
from qtpy.QtCore import QSize, Qt
from qtpy.QtGui import QPixmap

from manim_slides.config import Config, PresentationConfig
from manim_slides.present.player import Player, ScaledPixmapLabel


class TestScaledPixmapLabel:
    def test_large_pixmap_does_not_grow_label(self, qtbot: QtBot) -> None:
        label = ScaledPixmapLabel()
        qtbot.addWidget(label)
        pixmap = QPixmap(2560, 1600)
        pixmap.fill(Qt.GlobalColor.white)
        label.setPixmap(pixmap)
        label.resize(400, 400)
        label.show()

        assert label.size() == QSize(400, 400)
        shown = label.pixmap().deviceIndependentSize()
        assert shown.width() == 400
        assert shown.height() == 250


class TestPlayer:
    def test_window_smaller_than_resolution(
        self, qtbot: QtBot, presentation_config: PresentationConfig
    ) -> None:
        # A video resolution larger than the window, in logical pixels, is common
        # on high-DPI screens (e.g., 2560x1600 video on a 1728x1117 Retina display).
        presentation_config = presentation_config.model_copy(
            update={"resolution": (4000, 2500)}
        )
        player = Player(Config(), [presentation_config])
        qtbot.addWidget(player)
        qtbot.addWidget(player.info)
        player.resize(800, 500)
        player.setVisible(True)

        assert player.width() == 800
        assert player.media_stack.width() <= player.width()
        assert player.video_widget.width() <= player.width()
