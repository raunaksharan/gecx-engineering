from collections.abc import Iterable
from gecx_platform.control_plane.models import EvidenceRecord


class EvidenceLedger:
    """Append-only execution evidence store.

    A production implementation would persist these records to durable,
    access-controlled storage. The interface is intentionally tiny so the
    control plane does not depend on one database technology.
    """

    def __init__(self) -> None:
        self._records: list[EvidenceRecord] = []

    def record(self, item: EvidenceRecord) -> None:
        self._records.append(item)

    def by_workflow(self, workflow_id: str) -> Iterable[EvidenceRecord]:
        return (
            item for item in self._records
            if item.context.workflow_id == workflow_id
        )

    def count(self) -> int:
        return len(self._records)
