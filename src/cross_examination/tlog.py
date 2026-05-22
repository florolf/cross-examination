from typing import Protocol

from tlog_scales import tlog

class LogAPI(Protocol):
    origin: str

    def get_checkpoint(self) -> tlog.Checkpoint:
        ...

    def get_consistency_proof(self, old_size: int, new_size: int) -> tlog.ConsistencyProof:
        ...
