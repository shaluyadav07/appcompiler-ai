from fastapi import APIRouter
from pipeline.intent_extractor import extract
from pipeline.system_designer import design
from pipeline.schema_generator import generate
from pipeline.validator import validate
from pipeline.repair_engine import repair

router=APIRouter()

@router.post("/generate")

def create(data:dict):

    intent=extract(data)

    architecture=design(intent)

    schema=generate(
        architecture
    )

    if not validate(schema):

        schema=repair(
            schema
        )

    return schema
