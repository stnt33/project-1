class Television:
    """
    Television model class for the project.
    """

    MIN_VOLUME = 0
    MAX_VOLUME = 2
    MIN_CHANNEL = 0
    MAX_CHANNEL = 3

    def __init__(self) -> None:
        """Initialize TV attributes."""
        self.__status = False       # TV power off
        self.__muted = False
        self.__volume = Television.MIN_VOLUME
        self.__channel = Television.MIN_CHANNEL

    #POWER & MUTE

    def power(self) -> None:
        """Turn the TV on or off."""
        self.__status = not self.__status

    def mute(self) -> None:
        """Mute or unmute the TV."""
        if self.__status:
            self.__muted = not self.__muted

    #CHANNEL CONTROL

    def channel_up(self) -> None:
        """Increase channel with wrap."""
        if self.__status:
            if self.__channel < Television.MAX_CHANNEL:
                self.__channel += 1
            else:
                self.__channel = Television.MIN_CHANNEL

    def channel_down(self) -> None:
        """Decrease channel with wrap."""
        if self.__status:
            if self.__channel > Television.MIN_CHANNEL:
                self.__channel -= 1
            else:
                self.__channel = Television.MAX_CHANNEL

    #VOLUME CONTROL

    def volume_up(self) -> None:
        """Increase volume and unmute."""
        if self.__status:
            self.__muted = False
            if self.__volume < Television.MAX_VOLUME:
                self.__volume += 1

    def volume_down(self) -> None:
        """Decrease volume and unmute."""
        if self.__status:
            self.__muted = False
            if self.__volume > Television.MIN_VOLUME:
                self.__volume -= 1

    # GETTERS

    def get_channel(self) -> int:
        return self.__channel

    def get_volume(self) -> int:
        return self.__volume

    def get_power(self) -> bool:
        return self.__status

    def is_muted(self) -> bool:
        return self.__muted



    def __str__(self) -> str:
        """Return string that shows TV status."""
        if self.__muted:
            display_volume = 0
        else:
            display_volume = self.__volume

        return f"Power = {self.__status}, Channel = {self.__channel}, Volume = {display_volume}"
