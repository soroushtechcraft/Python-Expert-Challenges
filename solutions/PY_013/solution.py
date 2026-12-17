from dataclasses import dataclass


class InjectedFault(RuntimeError):
    pass


@dataclass
class FaultPlan:
    fail_on_calls: frozenset[int]
    _calls: int = 0

    def __post_init__(self):
        if any(
            isinstance(number, bool) or not isinstance(number, int) or number < 1
            for number in self.fail_on_calls
        ):
            raise ValueError("fault indices must be positive")

    @property
    def calls(self):
        return self._calls

    def checkpoint(self):
        self._calls += 1
        if self._calls in self.fail_on_calls:
            raise InjectedFault(f"failure at checkpoint {self._calls}")


def run_with_recovery(operation, plan, *, retries):
    if isinstance(retries, bool) or not isinstance(retries, int) or retries < 0:
        raise ValueError("retries must be non-negative")
    attempt = 0
    while True:
        try:
            plan.checkpoint()
            return operation()
        except InjectedFault:
            if attempt >= retries:
                raise
            attempt += 1
