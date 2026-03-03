"""In-memory event bus"""
from typing import Callable, List, Dict, Any
from datetime import datetime
from uuid import uuid4
from app.core.logger import logger


class Event:
    """Base event class"""
    def __init__(self, event_type: str, data: Dict[str, Any]):
        self.id = str(uuid4())
        self.event_type = event_type
        self.data = data
        self.timestamp = datetime.utcnow()


class EventBus:
    """In-memory event bus for event-driven architecture"""
    
    def __init__(self):
        self.handlers: Dict[str, List[Callable]] = {}
        self.events_history: List[Event] = []
    
    def subscribe(self, event_type: str, handler: Callable):
        """Subscribe to event"""
        if event_type not in self.handlers:
            self.handlers[event_type] = []
        self.handlers[event_type].append(handler)
        logger.info(f"Subscribed to {event_type} with {handler.__name__}")
    
    def unsubscribe(self, event_type: str, handler: Callable):
        """Unsubscribe from event"""
        if event_type in self.handlers and handler in self.handlers[event_type]:
            self.handlers[event_type].remove(handler)
            logger.info(f"Unsubscribed from {event_type}")
    
    async def emit(self, event: Event):
        """Emit event"""
        self.events_history.append(event)
        logger.info(f"Event emitted: {event.event_type}")
        
        if event.event_type in self.handlers:
            for handler in self.handlers[event.event_type]:
                try:
                    await handler(event)
                except Exception as e:
                    logger.error(f"Error handling event {event.event_type}: {e}")
    
    async def emit_event(self, event_type: str, data: Dict[str, Any]):
        """Emit event with type and data"""
        event = Event(event_type, data)
        await self.emit(event)
    
    def get_events_history(self) -> List[Event]:
        """Get events history"""
        return self.events_history


# Global event bus instance
event_bus = EventBus()
