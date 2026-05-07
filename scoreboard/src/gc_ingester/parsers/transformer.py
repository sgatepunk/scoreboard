from typing import Dict, Any, Type, TypeVar, Generic
from ..models.base import GCBaseModel
from ..models.game import Game
from ..models.team import Team
from ..models.event import Event

T = TypeVar('T', bound=GCBaseModel)

class BaseTransformer(Generic[T]):
    model_class: Type[T]

    def transform(self, raw_data: Dict[str, Any]) -> T:
        return self.model_class.model_validate(raw_data)

class GameTransformer(BaseTransformer[Game]):
    model_class = Game

class TeamTransformer(BaseTransformer[Team]):
    model_class = Team

class EventTransformer(BaseTransformer[Event]):
    model_class = Event
