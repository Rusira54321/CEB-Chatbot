"""Errors that can safely be returned to the frontend."""


class PipelineError(Exception):
    def __init__(self, code: str, message: str, status_code: int = 502):
        super().__init__(code)
        self.code = code
        self.public_message = message
        self.status_code = status_code