from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    linked_employee_id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    linked_employee_id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Employees(BaseModel):
    employee_code: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    official_email: Optional[str]=None
    reporting_manager_id: Optional[int]=None
    department: Optional[str]=None
    status: Optional[str]=None


class ReadEmployees(BaseModel):
    employee_code: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    official_email: Optional[str]=None
    reporting_manager_id: Optional[int]=None
    department: Optional[str]=None
    status: Optional[str]=None
    class Config:
        from_attributes = True


class LeaveTypes(BaseModel):
    name: Optional[str]=None
    annual_quota: Optional[int]=None
    is_paid: Optional[int]=None
    requires_document: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None


class ReadLeaveTypes(BaseModel):
    name: Optional[str]=None
    annual_quota: Optional[int]=None
    is_paid: Optional[int]=None
    requires_document: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class LeaveRequests(BaseModel):
    employee_id: Optional[int]=None
    leave_type_id: Optional[int]=None
    start_date: Optional[datetime.date]=None
    total_days: Optional[float]=None
    reason: Optional[str]=None
    status: Optional[str]=None
    manager_id: Optional[int]=None


class ReadLeaveRequests(BaseModel):
    employee_id: Optional[int]=None
    leave_type_id: Optional[int]=None
    start_date: Optional[datetime.date]=None
    total_days: Optional[float]=None
    reason: Optional[str]=None
    status: Optional[str]=None
    manager_id: Optional[int]=None
    class Config:
        from_attributes = True


class Announcements(BaseModel):
    title: Optional[str]=None
    description: Optional[str]=None
    category: Optional[str]=None
    visibility: Optional[str]=None
    created_by_user_id: Optional[int]=None
    created_on: Optional[Any]=None
    valid_till: Optional[datetime.date]=None


class ReadAnnouncements(BaseModel):
    title: Optional[str]=None
    description: Optional[str]=None
    category: Optional[str]=None
    visibility: Optional[str]=None
    created_by_user_id: Optional[int]=None
    created_on: Optional[Any]=None
    valid_till: Optional[datetime.date]=None
    class Config:
        from_attributes = True


class Assets(BaseModel):
    asset_tag: Optional[str]=None
    asset_type: Optional[str]=None
    serial_number: Optional[str]=None
    assigned_to_employee_id: Optional[int]=None
    issued_on: Optional[datetime.date]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadAssets(BaseModel):
    asset_tag: Optional[str]=None
    asset_type: Optional[str]=None
    serial_number: Optional[str]=None
    assigned_to_employee_id: Optional[int]=None
    issued_on: Optional[datetime.date]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Attendance(BaseModel):
    employee_id: Optional[int]=None
    date: Optional[datetime.date]=None
    check_in_time: Optional[Any]=None
    check_out_time: Optional[Any]=None
    work_hours: Optional[float]=None
    attendance_status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadAttendance(BaseModel):
    employee_id: Optional[int]=None
    date: Optional[datetime.date]=None
    check_in_time: Optional[Any]=None
    check_out_time: Optional[Any]=None
    work_hours: Optional[float]=None
    attendance_status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class LeaveBalances(BaseModel):
    employee_id: Optional[int]=None
    leave_type_id: Optional[int]=None
    year: Optional[int]=None
    opening_balance: Optional[float]=None
    availed: Optional[float]=None
    remaining: Optional[float]=None
    updated_at: Optional[Any]=None


class ReadLeaveBalances(BaseModel):
    employee_id: Optional[int]=None
    leave_type_id: Optional[int]=None
    year: Optional[int]=None
    opening_balance: Optional[float]=None
    availed: Optional[float]=None
    remaining: Optional[float]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Documents(BaseModel):
    employee_id: Optional[int]=None
    document_type: Optional[str]=None
    file_url: Optional[str]=None
    uploaded_by_user_id: Optional[int]=None
    is_confidential: Optional[int]=None
    created_at: Optional[Any]=None


class ReadDocuments(BaseModel):
    employee_id: Optional[int]=None
    document_type: Optional[str]=None
    file_url: Optional[str]=None
    uploaded_by_user_id: Optional[int]=None
    is_confidential: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class ExitProcesses(BaseModel):
    employee_id: Optional[int]=None
    last_working_date: Optional[datetime.date]=None
    exit_reason: Optional[str]=None
    clearance_status: Optional[str]=None
    assets_cleared: Optional[int]=None
    documents_cleared: Optional[int]=None
    created_at: Optional[Any]=None


class ReadExitProcesses(BaseModel):
    employee_id: Optional[int]=None
    last_working_date: Optional[datetime.date]=None
    exit_reason: Optional[str]=None
    clearance_status: Optional[str]=None
    assets_cleared: Optional[int]=None
    documents_cleared: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    linked_employee_id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    linked_employee_id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeaveBalancesId(BaseModel):
    id: int = Field(...)
    employee_id: Optional[int]=None
    leave_type_id: Optional[int]=None
    year: Optional[int]=None
    opening_balance: Optional[Any]=None
    availed: Optional[Any]=None
    remaining: Optional[Any]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostEmployees(BaseModel):
    employee_code: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    official_email: Optional[str]=None
    reporting_manager_id: Optional[int]=None
    department: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutEmployeesId(BaseModel):
    id: int = Field(...)
    employee_code: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    official_email: Optional[str]=None
    reporting_manager_id: Optional[int]=None
    department: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostAttendance(BaseModel):
    employee_id: Optional[int]=None
    date: Optional[Any]=None
    check_in_time: Optional[str]=None
    check_out_time: Optional[str]=None
    work_hours: Optional[Any]=None
    attendance_status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAttendanceId(BaseModel):
    id: int = Field(...)
    employee_id: Optional[int]=None
    date: Optional[Any]=None
    check_in_time: Optional[str]=None
    check_out_time: Optional[str]=None
    work_hours: Optional[Any]=None
    attendance_status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeaveRequests(BaseModel):
    employee_id: Optional[int]=None
    leave_type_id: Optional[int]=None
    start_date: Optional[Any]=None
    total_days: Optional[Any]=None
    reason: Optional[str]=None
    status: Optional[str]=None
    manager_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutLeaveRequestsId(BaseModel):
    id: int = Field(...)
    employee_id: Optional[int]=None
    leave_type_id: Optional[int]=None
    start_date: Optional[Any]=None
    total_days: Optional[Any]=None
    reason: Optional[str]=None
    status: Optional[str]=None
    manager_id: Optional[int]=None

    class Config:
        from_attributes = True



class PostDocuments(BaseModel):
    employee_id: Optional[int]=None
    document_type: Optional[str]=None
    file_url: Optional[str]=None
    uploaded_by_user_id: Optional[int]=None
    is_confidential: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutDocumentsId(BaseModel):
    id: int = Field(...)
    employee_id: Optional[int]=None
    document_type: Optional[str]=None
    file_url: Optional[str]=None
    uploaded_by_user_id: Optional[int]=None
    is_confidential: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutExitProcessesId(BaseModel):
    id: int = Field(...)
    employee_id: Optional[int]=None
    last_working_date: Optional[Any]=None
    exit_reason: Optional[str]=None
    clearance_status: Optional[str]=None
    assets_cleared: Optional[int]=None
    documents_cleared: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeaveTypes(BaseModel):
    name: Optional[str]=None
    annual_quota: Optional[int]=None
    is_paid: Optional[int]=None
    requires_document: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAssets(BaseModel):
    asset_tag: Optional[str]=None
    asset_type: Optional[str]=None
    serial_number: Optional[str]=None
    assigned_to_employee_id: Optional[int]=None
    issued_on: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAnnouncementsId(BaseModel):
    id: int = Field(...)
    title: Optional[str]=None
    description: Optional[str]=None
    category: Optional[str]=None
    visibility: Optional[str]=None
    created_by_user_id: Optional[int]=None
    created_on: Optional[str]=None
    valid_till: Optional[Any]=None

    class Config:
        from_attributes = True



class PostAnnouncements(BaseModel):
    title: Optional[str]=None
    description: Optional[str]=None
    category: Optional[str]=None
    visibility: Optional[str]=None
    created_by_user_id: Optional[int]=None
    created_on: Optional[str]=None
    valid_till: Optional[Any]=None

    class Config:
        from_attributes = True



class PostLeaveBalances(BaseModel):
    employee_id: Optional[int]=None
    leave_type_id: Optional[int]=None
    year: Optional[int]=None
    opening_balance: Optional[Any]=None
    availed: Optional[Any]=None
    remaining: Optional[Any]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAssetsId(BaseModel):
    id: int = Field(...)
    asset_tag: Optional[str]=None
    asset_type: Optional[str]=None
    serial_number: Optional[str]=None
    assigned_to_employee_id: Optional[int]=None
    issued_on: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostExitProcesses(BaseModel):
    employee_id: Optional[int]=None
    last_working_date: Optional[Any]=None
    exit_reason: Optional[str]=None
    clearance_status: Optional[str]=None
    assets_cleared: Optional[int]=None
    documents_cleared: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutLeaveTypesId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    annual_quota: Optional[int]=None
    is_paid: Optional[int]=None
    requires_document: Optional[int]=None
    is_active: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLeaveRequestsIdQueryParams(BaseModel):
    """Query parameter validation for get_leave_requests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAttendanceIdQueryParams(BaseModel):
    """Query parameter validation for delete_attendance_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLeaveTypesIdQueryParams(BaseModel):
    """Query parameter validation for delete_leave_types_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAssetsIdQueryParams(BaseModel):
    """Query parameter validation for delete_assets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAttendanceIdQueryParams(BaseModel):
    """Query parameter validation for get_attendance_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAnnouncementsIdQueryParams(BaseModel):
    """Query parameter validation for delete_announcements_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDocumentsIdQueryParams(BaseModel):
    """Query parameter validation for get_documents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLeaveRequestsIdQueryParams(BaseModel):
    """Query parameter validation for delete_leave_requests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAssetsIdQueryParams(BaseModel):
    """Query parameter validation for get_assets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDocumentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_documents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLeaveBalancesIdQueryParams(BaseModel):
    """Query parameter validation for get_leave_balances_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLeaveTypesIdQueryParams(BaseModel):
    """Query parameter validation for get_leave_types_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetExitProcessesIdQueryParams(BaseModel):
    """Query parameter validation for get_exit_processes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAnnouncementsIdQueryParams(BaseModel):
    """Query parameter validation for get_announcements_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEmployeesIdQueryParams(BaseModel):
    """Query parameter validation for get_employees_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLeaveBalancesIdQueryParams(BaseModel):
    """Query parameter validation for delete_leave_balances_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteExitProcessesIdQueryParams(BaseModel):
    """Query parameter validation for delete_exit_processes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEmployeesIdQueryParams(BaseModel):
    """Query parameter validation for delete_employees_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
