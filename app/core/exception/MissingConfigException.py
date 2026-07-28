class MissingConfigException(Exception):
    def __init__(self, *config: str) -> None:
        self.config = config
        super().__init__("Missing config: {}".format(", ".join(config)))