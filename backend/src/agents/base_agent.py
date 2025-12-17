from abc import ABC, abstractmethod
from typing import Dict, Any, Optional
import logging

logging.basicConfig(level=logging.INFO)


class BaseAgent(ABC):
    def __init__(self, name: str):
        self.name = name
        self.logger = logging.getLogger(name)
    
    @abstractmethod
    async def process(self, data: Dict[str, Any]) -> Dict[str, Any]:
        pass
    
    def log_info(self, message: str) -> None:
        self.logger.info(f"[{self.name}] {message}")
    
    def log_error(self, message: str) -> None:
        self.logger.error(f"[{self.name}] {message}")
    
    def log_warning(self, message: str) -> None:
        self.logger.warning(f"[{self.name}] {message}")
