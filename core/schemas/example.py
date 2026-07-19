# SAMPLE — delete this file (and the matching block in core/api/router.py) once you add real schemas.
from ninja import Schema


class ExampleIn(Schema):
    name: str


class ExampleOut(Schema):
    message: str
