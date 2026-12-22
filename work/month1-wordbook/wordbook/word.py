from dataclasses import dataclass,field
from dataclasses_json import DataClassJsonMixin, config
from datetime import datetime
@dataclass
class Word(DataClassJsonMixin):
    word: str
    meaning: str
    created_time: datetime = field(metadata=config(encoder=datetime.isoformat,decoder=datetime.fromisoformat))
