from ninja import NinjaAPI

api = NinjaAPI()
# api.add_router("/endpoint", router_name)


# --- SAMPLE — delete this block and core/schemas/example.py once you add real endpoints ---
from core.schemas.example import ExampleIn, ExampleOut


@api.post("/example", response=ExampleOut)
def example(request, payload: ExampleIn):
    return {"message": f"Hello, {payload.name}!"}


# --- end sample ---
