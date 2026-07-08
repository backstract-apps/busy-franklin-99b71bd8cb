from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class CheckIns(BaseModel):
    habit_id: int
    checked_date_dt: Any
    completed_at_dt: Optional[Any]=None
    streak_at_checkin: Optional[Union[int, float]]=None


class ReadCheckIns(BaseModel):
    habit_id: int
    checked_date_dt: Any
    completed_at_dt: Optional[Any]=None
    streak_at_checkin: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class Habits(BaseModel):
    user_id: int
    name: str
    gradient_color: str
    frequency_type: str
    frequency_days: Optional[str]=None
    reminder_time: Optional[str]=None
    is_archived: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadHabits(BaseModel):
    user_id: int
    name: str
    gradient_color: str
    frequency_type: str
    frequency_days: Optional[str]=None
    reminder_time: Optional[str]=None
    is_archived: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class StreakSnapshots(BaseModel):
    habit_id: int
    current_streak: Optional[Union[int, float]]=None
    longest_streak: Optional[Union[int, float]]=None
    total_completions: Optional[Union[int, float]]=None
    last_checked_date_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadStreakSnapshots(BaseModel):
    habit_id: int
    current_streak: Optional[Union[int, float]]=None
    longest_streak: Optional[Union[int, float]]=None
    total_completions: Optional[Union[int, float]]=None
    last_checked_date_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostStreakSnapshots(BaseModel):
    habit_id: int = Field(...)
    current_streak: Optional[int]=None
    longest_streak: Optional[int]=None
    total_completions: Optional[int]=None
    last_checked_date_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostHabits(BaseModel):
    user_id: int = Field(...)
    name: str = Field(..., max_length=255)
    gradient_color: str = Field(..., max_length=50)
    frequency_type: str = Field(..., max_length=50)
    frequency_days: Optional[str]=None
    reminder_time: Optional[str]=None
    is_archived: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutHabitsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: int = Field(...)
    name: str = Field(..., max_length=255)
    gradient_color: str = Field(..., max_length=50)
    frequency_type: str = Field(..., max_length=50)
    frequency_days: Optional[str]=None
    reminder_time: Optional[str]=None
    is_archived: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCheckIns(BaseModel):
    habit_id: int = Field(...)
    checked_date_dt: str = Field(..., max_length=100)
    completed_at_dt: Optional[str]=None
    streak_at_checkin: Optional[int]=None

    class Config:
        from_attributes = True



class PutCheckInsId(BaseModel):
    id: str = Field(..., max_length=100)
    habit_id: int = Field(...)
    checked_date_dt: str = Field(..., max_length=100)
    completed_at_dt: Optional[str]=None
    streak_at_checkin: Optional[int]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutStreakSnapshotsId(BaseModel):
    id: str = Field(..., max_length=100)
    habit_id: Union[int, float] = Field(...)
    current_streak: Optional[Union[int, float]]=None
    longest_streak: Optional[Union[int, float]]=None
    total_completions: Optional[Union[int, float]]=None
    last_checked_date_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetStreakSnapshotsIdQueryParams(BaseModel):
    """Query parameter validation for get_streak_snapshots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetHabitsIdQueryParams(BaseModel):
    """Query parameter validation for get_habits_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCheckInsIdQueryParams(BaseModel):
    """Query parameter validation for get_check_ins_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCheckInsIdQueryParams(BaseModel):
    """Query parameter validation for delete_check_ins_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStreakSnapshotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_streak_snapshots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteHabitsIdQueryParams(BaseModel):
    """Query parameter validation for delete_habits_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
