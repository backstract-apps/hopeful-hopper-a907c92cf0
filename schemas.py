from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    department: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    department: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Notebooks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    department: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadNotebooks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    department: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Notes(BaseModel):
    notebook_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    body: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadNotes(BaseModel):
    notebook_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    body: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AuditLogs(BaseModel):
    note_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    action: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAuditLogs(BaseModel):
    note_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    action: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    department: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    department: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostNotes(BaseModel):
    notebook_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    body: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotesId(BaseModel):
    id: Union[int, float] = Field(...)
    notebook_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    body: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAuditLogs(BaseModel):
    note_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    action: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAuditLogsId(BaseModel):
    id: Union[int, float] = Field(...)
    note_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    action: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostNotebooks(BaseModel):
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    department: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotebooksId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    title: Optional[str]=None
    department: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNotebooksIdQueryParams(BaseModel):
    """Query parameter validation for get_notebooks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNotesIdQueryParams(BaseModel):
    """Query parameter validation for get_notes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotesIdQueryParams(BaseModel):
    """Query parameter validation for delete_notes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAuditLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_audit_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAuditLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_audit_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotebooksIdQueryParams(BaseModel):
    """Query parameter validation for delete_notebooks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
