from typing import List, Optional, Dict, Any
from pydantic import BaseModel, conint, constr, validator

class ScheduleSerializer(BaseModel):
    id: Optional[conint(ge=1)]
    task_id: conint(ge=1)
    budgeted_hours: conint(ge=0)

    @validator('id')
    def validate_id(cls, v):
        if v is not None and v <= 0:
            raise ValueError('Invalid schedule_id provided for deletion.')
        return v

    @validator('budgeted_hours')
    def validate_budgeted_hours(cls, v):
        if v < 0 or v > 168:  # Assuming a maximum of 168 hours in a week
            raise ValueError('budgeted_hours must be between 0 and 168.')
        return v

class PostSerializer(BaseModel):
    schedules: List[ScheduleSerializer]

    @validator('schedules')
    def validate_unique_schedule_ids(cls, v):
        schedule_ids = [schedule.task_id for schedule in v]
        if len(schedule_ids) != len(set(schedule_ids)):
            raise ValueError('schedule_id must be unique.')
        return v

class ProjectSerializer(BaseModel):
    name: constr(min_length=1)
    description: Optional[str]
    is_deleted: bool

class ClientSerializer(BaseModel):
    client_id: conint(ge=1)
    client_name: constr(min_length=1)

class WorkblockDeleteSerializer(BaseModel):
    id: conint(ge=1)

class UserSerializer(BaseModel):
    user_id: conint(ge=1)
    name: constr(min_length=1)
    email: constr(regex=r'^[\w\.-]+@[\w\.-]+\.\w+$')

class ApiKeySerializer(BaseModel):
    key: constr(min_length=1)

class TimeEntryResponseSerializer(BaseModel):
    entry_id: conint(ge=1)
    description: str
    duration: conint(ge=0)
    start_time: str
    end_time: str

class TimeEntryUpdateSerializer(BaseModel):
    entry_id: conint(ge=1)
    start_time: str
    end_time: str
    description: Optional[str]
    tags: Optional[List[str]]

    @validator('start_time', 'end_time')
    def validate_time_format(cls, v):
        # Assuming ISO 8601 format validation
        if not isinstance(v, str) or len(v) == 0:
            raise ValueError('start_time and end_time must be in ISO 8601 format.')
        return v

class ActiveClientSerializer(BaseModel):
    client_id: conint(ge=1)
    client_name: constr(min_length=1)

class JobRateSerializer(BaseModel):
    jobRate: conint(ge=0)
    branchId: conint(ge=1)

class SupplierArchiveSerializer(BaseModel):
    supplier_id: conint(ge=1)
    archived_status: bool

class InvoiceLineSerializer(BaseModel):
    # Fields to be specified based on the model
    pass

class StaffSerializer(BaseModel):
    id: conint(ge=1)
    name: constr(min_length=1)
    position: Optional[str]

class UserActivationSerializer(BaseModel):
    user_id: conint(ge=1)

class NoteSerializer(BaseModel):
    title: constr(min_length=1)
    content: str
    creation_date: str

class ProjectClientValidationSerializer(BaseModel):
    project_id: conint(ge=1)
    client_id: conint(ge=1)

class PurchaseOrderSerializer(BaseModel):
    id: conint(ge=1)
    job_id: conint(ge=1)
    client_name: constr(min_length=1)
    status: str
    date_created: str
    total_amount: conint(ge=0)

class JobRelatedExpenseSerializer(BaseModel):
    job_id: conint(ge=1)
    expense_type: str
    amount: conint(ge=0)
    date: str
    description: Optional[str]

class PsrEmailSerializer(BaseModel):
    # Fields to be specified based on the model
    pass

class FundLineItemSerializer(BaseModel):
    fund_line_item_ids: List[conint(ge=1)]

class JobNoteSerializer(BaseModel):
    note_id: conint(ge=1)
    job_id: conint(ge=1)
    note_content: str
    created_at: str

class PasswordResetSerializer(BaseModel):
    email: constr(regex=r'^[\w\.-]+@[\w\.-]+\.\w+$')

class TaskUpdateSerializer(BaseModel):
    task_id: conint(ge=1)
    status: str
    priority: str

class TaskSerializer(BaseModel):
    id: conint(ge=1)
    name: constr(min_length=1)
    toggl_id: Optional[str]