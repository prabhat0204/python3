from typing import List, Dict, Any
from pydantic import BaseModel, validator, ValidationError

class JobRateSerializer(BaseModel):
    job_type: str
    rate: float
    status: str

    @validator('job_type')
    def validate_job_type(cls, value: str) -> str:
        valid_job_types = ['full-time', 'part-time', 'contract']
        if value not in valid_job_types:
            raise ValueError(f'Invalid job type: {value}. Must be one of {valid_job_types}.')
        return value

    @validator('rate')
    def validate_rate(cls, value: float) -> float:
        if value < 0:
            raise ValueError('Rate must be a non-negative number.')
        return value

    @validator('status')
    def validate_status(cls, value: str) -> str:
        valid_statuses = ['active', 'inactive']
        if value not in valid_statuses:
            raise ValueError(f'Invalid status: {value}. Must be one of {valid_statuses}.')
        return value

    @classmethod
    def serialize(cls, job_rates: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        serialized_data = []
        for job_rate in job_rates:
            try:
                serialized_data.append(cls(**job_rate).dict())
            except ValidationError as e:
                print(f'Error serializing job rate: {e}')
        return serialized_data