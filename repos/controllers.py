from dataclasses import dataclass
import enum


class Status(enum.StrEnum):
    SUCCESS = "success"
    ERROR = "error"


@dataclass(frozen=True)
class DatabaseResponse[T]:
    status: Status
    content: list[T]

    @property
    def is_success(self):
        return self.status == Status.SUCCESS

    @property
    def is_empty(self):
        return len(self.content) == 0
