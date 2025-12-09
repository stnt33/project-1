from PyQt6.QtWidgets import QMainWindow
from PyQt6.QtGui import QPixmap
from gui import Ui_MainWindow
from television import Television


class RemoteWindow(QMainWindow):
    """
    Main window for the TV remote.
    Connects GUI buttons to the Television class.
    """

    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Lock window size
        self.setFixedSize(self.size())

        # TV object
        self.tv = Television()

        # Volume bar range
        self.ui.volumeBar.setMinimum(self.tv.MIN_VOLUME)
        self.ui.volumeBar.setMaximum(self.tv.MAX_VOLUME)

        # Connect buttons
        self.ui.powerbuttom.clicked.connect(self.power_clicked)
        self.ui.mutebutton.clicked.connect(self.mute_clicked)
        self.ui.channelupbuttom.clicked.connect(self.channel_up_clicked)
        self.ui.channeldownbutton.clicked.connect(self.channel_down_clicked)
        self.ui.volumeupbuttom.clicked.connect(self.volume_up_clicked)
        self.ui.volumedownbuttom.clicked.connect(self.volume_down_clicked)

        # Display the starting screen
        self.update_display()

    def update_display(self):

        # Status text at the top of the window
        self.setWindowTitle(str(self.tv))

        #Channel image display
        channel = self.tv.get_channel()

        if channel == 0:
            image_file = "sport.png"
        elif channel == 1:
            image_file = "netflix.png"
        elif channel == 2:
            image_file = "news.png"
        else:
            image_file = "movies.png"

        pixmap = QPixmap(image_file)
        """
        AI helped! Figure out how to load and display the image
        """
        self.ui.channelimage.setPixmap(pixmap)
        self.ui.channelimage.setScaledContents(True)

        # Volume bar handling
        if not self.tv.get_power():
            # TV OFF → disable bar + show zero
            self.ui.volumeBar.setEnabled(False)
            self.ui.volumeBar.setValue(0)
        else:
            if self.tv.is_muted():
                self.ui.volumeBar.setEnabled(False)
                self.ui.volumeBar.setValue(0)
            else:
                self.ui.volumeBar.setEnabled(True)
                self.ui.volumeBar.setValue(self.tv.get_volume())

    # Button Functions

    def power_clicked(self):
        self.tv.power()
        self.update_display()

    def mute_clicked(self):
        self.tv.mute()
        self.update_display()

    def channel_up_clicked(self):
        self.tv.channel_up()
        self.update_display()

    def channel_down_clicked(self):
        self.tv.channel_down()
        self.update_display()

    def volume_up_clicked(self):
        self.tv.volume_up()
        self.update_display()

    def volume_down_clicked(self):
        self.tv.volume_down()
        self.update_display()
