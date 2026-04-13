"""
 Кастомные ошибки проекта
"""


class BaseAppError(Exception):
    pass


class DataFormatError(BaseAppError):
    pass


class ValidationError(BaseAppError):
    pass
