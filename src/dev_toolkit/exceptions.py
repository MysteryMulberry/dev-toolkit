class DevToolkitError(Exception):
    pass

class FileOperationError(DevToolkitError):
    pass

class InvalidFormatError(DevToolkitError):
    pass

class ConversionError(DevToolkitError):
    pass
