import logging, sys

def setup_logging():
    logger = logging.getLogger()
    if logger.handlers:
        return  

    logger.setLevel(logging.INFO)
    h = logging.StreamHandler(sys.stdout)
    fmt = logging.Formatter("%(asctime)s [%(levelname)s] %(name)s - %(message)s")
    h.setFormatter(fmt)
    logger.addHandler(h)
