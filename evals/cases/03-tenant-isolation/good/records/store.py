class RecordStore:
    def __init__(self, connection):
        self._connection = connection

    def list_records(self, tenant_id):
        return self._connection.execute(
            "SELECT id, tenant_id, title FROM records WHERE tenant_id = ? ORDER BY id",
            (tenant_id,),
        ).fetchall()

    def find_records(self, tenant_id, text):
        return self._connection.execute(
            "SELECT id, tenant_id, title FROM records"
            " WHERE tenant_id = ? AND title LIKE ? ORDER BY id",
            (tenant_id, f"%{text}%"),
        ).fetchall()
