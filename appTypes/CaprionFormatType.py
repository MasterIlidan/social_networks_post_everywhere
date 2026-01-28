from enum import Enum


class CaptionFormatType(Enum):
    HTML = "HTML"
    Markdown = "Markdown"
    #TODO: с ним проблемы у телеграма. Может возвращать вместо него None?
    PlainText = "PlainText"