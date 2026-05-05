import logging
import os
from datetime import datetime

def setupLogger(logDir="logs", logName=None):
    os.makedirs(logDir, exist_ok=True)
    
    if logName is None:
        logName = datetime.now().strftime("run_%Y%m%d_%H%M%S.log")
    
    logPath = os.path.join(logDir, logName)

    logger = logging.getLogger("EulerSolver")
    logger.setLevel(logging.INFO)

    # Avoid duplicate handlers
    if not logger.handlers:
        fileHandler = logging.FileHandler(logPath)
        consoleHandler = logging.StreamHandler()

        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )

        fileHandler.setFormatter(formatter)
        consoleHandler.setFormatter(formatter)

        logger.addHandler(fileHandler)
        logger.addHandler(consoleHandler)

    return logger, logPath

def logSimulationConfig(logger, solverConfig: dict, testCaseConfig: dict):
    logger.info("----- SIMULATION CONFIGURATION -----")
    
    # Solver config
    logger.info("Solver Parameters:")
    for key, value in solverConfig.items():
        logger.info(f"  {key}: {value}")
    
    logger.info("")

    # Test case config (optional but useful)
    logger.info("Test Case Parameters:")
    for key, value in testCaseConfig.items():
        # Avoid dumping huge arrays/functions
        if callable(value):
            logger.info(f"  {key}: <function {value.__name__}>")
        else:
            logger.info(f"  {key}: {value}")

    logger.info("-----------------------------------")