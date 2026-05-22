from tlog_scales import tlog, reader, backend

class TilesLogAPI:
    def __init__(self, origin: str, location: str):
        self.origin = origin
        self.reader = reader.TilesReader(backend.make_backend(location))

    def get_checkpoint(self) -> tlog.Checkpoint:
        return self.reader.get_checkpoint()

    def get_consistency_proof(self, old_size: int, new_size: int) -> tlog.ConsistencyProof:
        return self.reader.get_consistency_proof(old_size, new_size)
