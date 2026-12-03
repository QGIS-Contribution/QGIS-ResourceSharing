import logging

from qgis.core import Qgis, QgsMessageLog

from qgis_resource_sharing.__about__ import __title__

LOGGERNAME = __title__


def setup_logger():
    """Setup logger for the plugin. Should be called only once."""
    logger = logging.getLogger(LOGGERNAME)
    # logger.setLevel(logging.DEBUG)  # Development
    logger.setLevel(logging.INFO)  # Deploy
    # Add handler for qgis logger once
    qgis_handler = QgisLogger()
    is_registered = False
    handler_class_name = qgis_handler.__class__.__name__
    for logger_handler in logger.handlers:
        if logger_handler.__class__.__name__ == handler_class_name:
            is_registered = True
            break
    if not is_registered:
        logger.addHandler(qgis_handler)


class QgisLogger(logging.Handler):
    """A custom logger to emit the log to the QGIS message log."""

    def __init__(self):
        logging.Handler.__init__(self)
        fmt = "%(asctime)s %(filename)-18s %(levelname)-8s: %(message)s"
        fmt_date = "%Y-%m-%dT%T%Z"
        formatter = logging.Formatter(fmt, fmt_date)
        self.setFormatter(formatter)

    def emit(self, record):
        """
        Do whatever it takes to actually log the specified logging record.
        """
        qgislevel = Qgis.MessageLevel.Info  # for NOTSET, DEBUG and INFO
        # Mapping CRITICAL to Qgis.MessageLevel.Critical and ERROR to Qgis.MessageLevel.Warning:
        if record.levelno == logging.CRITICAL:
            qgislevel = Qgis.MessageLevel.Critical
        elif record.levelno == logging.ERROR:
            qgislevel = Qgis.MessageLevel.Warning
        elif record.levelno == logging.WARNING:
            qgislevel = Qgis.MessageLevel.Warning

        QgsMessageLog.logMessage(record.getMessage(), LOGGERNAME, level=qgislevel)
