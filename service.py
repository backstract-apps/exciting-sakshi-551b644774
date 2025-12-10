from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    linked_employee_id: int = raw_data.linked_employee_id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "is_active": is_active,
        "created_at": created_at,
        "updated_at": updated_at,
        "password_hash": password_hash,
        "linked_employee_id": linked_employee_id,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    linked_employee_id: int = raw_data.linked_employee_id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "is_active": is_active,
            "created_at": created_at,
            "updated_at": updated_at,
            "password_hash": password_hash,
            "linked_employee_id": linked_employee_id,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def put_leave_balances_id(db: Session, raw_data: schemas.PutLeaveBalancesId):
    id: int = raw_data.id
    employee_id: int = raw_data.employee_id
    leave_type_id: int = raw_data.leave_type_id
    year: int = raw_data.year
    opening_balance: float = raw_data.opening_balance
    availed: float = raw_data.availed
    remaining: float = raw_data.remaining
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.LeaveBalances)
    query = query.filter(and_(models.LeaveBalances.id == id))
    leave_balances_edited_record = query.first()

    if leave_balances_edited_record:
        for key, value in {
            "id": id,
            "year": year,
            "availed": availed,
            "remaining": remaining,
            "updated_at": updated_at,
            "employee_id": employee_id,
            "leave_type_id": leave_type_id,
            "opening_balance": opening_balance,
        }.items():
            setattr(leave_balances_edited_record, key, value)

        db.commit()
        db.refresh(leave_balances_edited_record)

        leave_balances_edited_record = (
            leave_balances_edited_record.to_dict()
            if hasattr(leave_balances_edited_record, "to_dict")
            else vars(leave_balances_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_balances_edited_record": leave_balances_edited_record},
    }
    return res


async def post_employees(db: Session, raw_data: schemas.PostEmployees):
    employee_code: str = raw_data.employee_code
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    official_email: str = raw_data.official_email
    reporting_manager_id: int = raw_data.reporting_manager_id
    department: str = raw_data.department
    status: str = raw_data.status

    record_to_be_added = {
        "status": status,
        "last_name": last_name,
        "department": department,
        "first_name": first_name,
        "employee_code": employee_code,
        "official_email": official_email,
        "reporting_manager_id": reporting_manager_id,
    }
    new_employees = models.Employees(**record_to_be_added)
    db.add(new_employees)
    db.commit()
    db.refresh(new_employees)
    employees_inserted_record = new_employees.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_inserted_record": employees_inserted_record},
    }
    return res


async def put_employees_id(db: Session, raw_data: schemas.PutEmployeesId):
    id: int = raw_data.id
    employee_code: str = raw_data.employee_code
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    official_email: str = raw_data.official_email
    reporting_manager_id: int = raw_data.reporting_manager_id
    department: str = raw_data.department
    status: str = raw_data.status

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.id == id))
    employees_edited_record = query.first()

    if employees_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "last_name": last_name,
            "department": department,
            "first_name": first_name,
            "employee_code": employee_code,
            "official_email": official_email,
            "reporting_manager_id": reporting_manager_id,
        }.items():
            setattr(employees_edited_record, key, value)

        db.commit()
        db.refresh(employees_edited_record)

        employees_edited_record = (
            employees_edited_record.to_dict()
            if hasattr(employees_edited_record, "to_dict")
            else vars(employees_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_edited_record": employees_edited_record},
    }
    return res


async def post_attendance(db: Session, raw_data: schemas.PostAttendance):
    employee_id: int = raw_data.employee_id
    date: datetime.date = convert_to_datetime(raw_data.date)
    check_in_time: str = convert_to_datetime(raw_data.check_in_time)
    check_out_time: str = convert_to_datetime(raw_data.check_out_time)
    work_hours: float = raw_data.work_hours
    attendance_status: str = raw_data.attendance_status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "date": date,
        "created_at": created_at,
        "work_hours": work_hours,
        "employee_id": employee_id,
        "check_in_time": check_in_time,
        "check_out_time": check_out_time,
        "attendance_status": attendance_status,
    }
    new_attendance = models.Attendance(**record_to_be_added)
    db.add(new_attendance)
    db.commit()
    db.refresh(new_attendance)
    attendance_inserted_record = new_attendance.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_inserted_record": attendance_inserted_record},
    }
    return res


async def put_attendance_id(db: Session, raw_data: schemas.PutAttendanceId):
    id: int = raw_data.id
    employee_id: int = raw_data.employee_id
    date: datetime.date = convert_to_datetime(raw_data.date)
    check_in_time: str = convert_to_datetime(raw_data.check_in_time)
    check_out_time: str = convert_to_datetime(raw_data.check_out_time)
    work_hours: float = raw_data.work_hours
    attendance_status: str = raw_data.attendance_status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Attendance)
    query = query.filter(and_(models.Attendance.id == id))
    attendance_edited_record = query.first()

    if attendance_edited_record:
        for key, value in {
            "id": id,
            "date": date,
            "created_at": created_at,
            "work_hours": work_hours,
            "employee_id": employee_id,
            "check_in_time": check_in_time,
            "check_out_time": check_out_time,
            "attendance_status": attendance_status,
        }.items():
            setattr(attendance_edited_record, key, value)

        db.commit()
        db.refresh(attendance_edited_record)

        attendance_edited_record = (
            attendance_edited_record.to_dict()
            if hasattr(attendance_edited_record, "to_dict")
            else vars(attendance_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_edited_record": attendance_edited_record},
    }
    return res


async def get_leave_requests_id(db: Session, id: int):

    query = db.query(models.LeaveRequests)
    query = query.filter(and_(models.LeaveRequests.id == id))

    leave_requests_one = query.first()

    leave_requests_one = (
        (
            leave_requests_one.to_dict()
            if hasattr(leave_requests_one, "to_dict")
            else vars(leave_requests_one)
        )
        if leave_requests_one
        else leave_requests_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_requests_one": leave_requests_one},
    }
    return res


async def post_leave_requests(db: Session, raw_data: schemas.PostLeaveRequests):
    employee_id: int = raw_data.employee_id
    leave_type_id: int = raw_data.leave_type_id
    start_date: datetime.date = convert_to_datetime(raw_data.start_date)
    total_days: float = raw_data.total_days
    reason: str = raw_data.reason
    status: str = raw_data.status
    manager_id: int = raw_data.manager_id

    record_to_be_added = {
        "reason": reason,
        "status": status,
        "manager_id": manager_id,
        "start_date": start_date,
        "total_days": total_days,
        "employee_id": employee_id,
        "leave_type_id": leave_type_id,
    }
    new_leave_requests = models.LeaveRequests(**record_to_be_added)
    db.add(new_leave_requests)
    db.commit()
    db.refresh(new_leave_requests)
    leave_requests_inserted_record = new_leave_requests.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_requests_inserted_record": leave_requests_inserted_record},
    }
    return res


async def put_leave_requests_id(db: Session, raw_data: schemas.PutLeaveRequestsId):
    id: int = raw_data.id
    employee_id: int = raw_data.employee_id
    leave_type_id: int = raw_data.leave_type_id
    start_date: datetime.date = convert_to_datetime(raw_data.start_date)
    total_days: float = raw_data.total_days
    reason: str = raw_data.reason
    status: str = raw_data.status
    manager_id: int = raw_data.manager_id

    query = db.query(models.LeaveRequests)
    query = query.filter(and_(models.LeaveRequests.id == id))
    leave_requests_edited_record = query.first()

    if leave_requests_edited_record:
        for key, value in {
            "id": id,
            "reason": reason,
            "status": status,
            "manager_id": manager_id,
            "start_date": start_date,
            "total_days": total_days,
            "employee_id": employee_id,
            "leave_type_id": leave_type_id,
        }.items():
            setattr(leave_requests_edited_record, key, value)

        db.commit()
        db.refresh(leave_requests_edited_record)

        leave_requests_edited_record = (
            leave_requests_edited_record.to_dict()
            if hasattr(leave_requests_edited_record, "to_dict")
            else vars(leave_requests_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_requests_edited_record": leave_requests_edited_record},
    }
    return res


async def post_documents(db: Session, raw_data: schemas.PostDocuments):
    employee_id: int = raw_data.employee_id
    document_type: str = raw_data.document_type
    file_url: str = raw_data.file_url
    uploaded_by_user_id: int = raw_data.uploaded_by_user_id
    is_confidential: int = raw_data.is_confidential
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "file_url": file_url,
        "created_at": created_at,
        "employee_id": employee_id,
        "document_type": document_type,
        "is_confidential": is_confidential,
        "uploaded_by_user_id": uploaded_by_user_id,
    }
    new_documents = models.Documents(**record_to_be_added)
    db.add(new_documents)
    db.commit()
    db.refresh(new_documents)
    documents_inserted_record = new_documents.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_inserted_record": documents_inserted_record},
    }
    return res


async def put_documents_id(db: Session, raw_data: schemas.PutDocumentsId):
    id: int = raw_data.id
    employee_id: int = raw_data.employee_id
    document_type: str = raw_data.document_type
    file_url: str = raw_data.file_url
    uploaded_by_user_id: int = raw_data.uploaded_by_user_id
    is_confidential: int = raw_data.is_confidential
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Documents)
    query = query.filter(and_(models.Documents.id == id))
    documents_edited_record = query.first()

    if documents_edited_record:
        for key, value in {
            "id": id,
            "file_url": file_url,
            "created_at": created_at,
            "employee_id": employee_id,
            "document_type": document_type,
            "is_confidential": is_confidential,
            "uploaded_by_user_id": uploaded_by_user_id,
        }.items():
            setattr(documents_edited_record, key, value)

        db.commit()
        db.refresh(documents_edited_record)

        documents_edited_record = (
            documents_edited_record.to_dict()
            if hasattr(documents_edited_record, "to_dict")
            else vars(documents_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_edited_record": documents_edited_record},
    }
    return res


async def get_attendance(db: Session):

    query = db.query(models.Attendance)

    attendance_all = query.all()
    attendance_all = (
        [new_data.to_dict() for new_data in attendance_all]
        if attendance_all
        else attendance_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_all": attendance_all},
    }
    return res


async def delete_attendance_id(db: Session, id: int):

    query = db.query(models.Attendance)
    query = query.filter(and_(models.Attendance.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        attendance_deleted = record_to_delete.to_dict()
    else:
        attendance_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_deleted": attendance_deleted},
    }
    return res


async def put_exit_processes_id(db: Session, raw_data: schemas.PutExitProcessesId):
    id: int = raw_data.id
    employee_id: int = raw_data.employee_id
    last_working_date: datetime.date = convert_to_datetime(raw_data.last_working_date)
    exit_reason: str = raw_data.exit_reason
    clearance_status: str = raw_data.clearance_status
    assets_cleared: int = raw_data.assets_cleared
    documents_cleared: int = raw_data.documents_cleared
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.ExitProcesses)
    query = query.filter(and_(models.ExitProcesses.id == id))
    exit_processes_edited_record = query.first()

    if exit_processes_edited_record:
        for key, value in {
            "id": id,
            "created_at": created_at,
            "employee_id": employee_id,
            "exit_reason": exit_reason,
            "assets_cleared": assets_cleared,
            "clearance_status": clearance_status,
            "documents_cleared": documents_cleared,
            "last_working_date": last_working_date,
        }.items():
            setattr(exit_processes_edited_record, key, value)

        db.commit()
        db.refresh(exit_processes_edited_record)

        exit_processes_edited_record = (
            exit_processes_edited_record.to_dict()
            if hasattr(exit_processes_edited_record, "to_dict")
            else vars(exit_processes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"exit_processes_edited_record": exit_processes_edited_record},
    }
    return res


async def get_exit_processes(db: Session):

    query = db.query(models.ExitProcesses)

    exit_processes_all = query.all()
    exit_processes_all = (
        [new_data.to_dict() for new_data in exit_processes_all]
        if exit_processes_all
        else exit_processes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"exit_processes_all": exit_processes_all},
    }
    return res


async def get_leave_balances(db: Session):

    query = db.query(models.LeaveBalances)

    leave_balances_all = query.all()
    leave_balances_all = (
        [new_data.to_dict() for new_data in leave_balances_all]
        if leave_balances_all
        else leave_balances_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_balances_all": leave_balances_all},
    }
    return res


async def delete_leave_types_id(db: Session, id: int):

    query = db.query(models.LeaveTypes)
    query = query.filter(and_(models.LeaveTypes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        leave_types_deleted = record_to_delete.to_dict()
    else:
        leave_types_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_types_deleted": leave_types_deleted},
    }
    return res


async def get_leave_requests(db: Session):

    query = db.query(models.LeaveRequests)

    leave_requests_all = query.all()
    leave_requests_all = (
        [new_data.to_dict() for new_data in leave_requests_all]
        if leave_requests_all
        else leave_requests_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_requests_all": leave_requests_all},
    }
    return res


async def post_leave_types(db: Session, raw_data: schemas.PostLeaveTypes):
    name: str = raw_data.name
    annual_quota: int = raw_data.annual_quota
    is_paid: int = raw_data.is_paid
    requires_document: int = raw_data.requires_document
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "is_paid": is_paid,
        "is_active": is_active,
        "created_at": created_at,
        "annual_quota": annual_quota,
        "requires_document": requires_document,
    }
    new_leave_types = models.LeaveTypes(**record_to_be_added)
    db.add(new_leave_types)
    db.commit()
    db.refresh(new_leave_types)
    leave_types_inserted_record = new_leave_types.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_types_inserted_record": leave_types_inserted_record},
    }
    return res


async def post_assets(db: Session, raw_data: schemas.PostAssets):
    asset_tag: str = raw_data.asset_tag
    asset_type: str = raw_data.asset_type
    serial_number: str = raw_data.serial_number
    assigned_to_employee_id: int = raw_data.assigned_to_employee_id
    issued_on: datetime.date = raw_data.issued_on
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "status": status,
        "asset_tag": asset_tag,
        "issued_on": issued_on,
        "asset_type": asset_type,
        "created_at": created_at,
        "serial_number": serial_number,
        "assigned_to_employee_id": assigned_to_employee_id,
    }
    new_assets = models.Assets(**record_to_be_added)
    db.add(new_assets)
    db.commit()
    db.refresh(new_assets)
    assets_inserted_record = new_assets.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_inserted_record": assets_inserted_record},
    }
    return res


async def put_announcements_id(db: Session, raw_data: schemas.PutAnnouncementsId):
    id: int = raw_data.id
    title: str = raw_data.title
    description: str = raw_data.description
    category: str = raw_data.category
    visibility: str = raw_data.visibility
    created_by_user_id: int = raw_data.created_by_user_id
    created_on: str = raw_data.created_on
    valid_till: datetime.date = raw_data.valid_till

    query = db.query(models.Announcements)
    query = query.filter(and_(models.Announcements.id == id))
    announcements_edited_record = query.first()

    if announcements_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "category": category,
            "created_on": created_on,
            "valid_till": valid_till,
            "visibility": visibility,
            "description": description,
            "created_by_user_id": created_by_user_id,
        }.items():
            setattr(announcements_edited_record, key, value)

        db.commit()
        db.refresh(announcements_edited_record)

        announcements_edited_record = (
            announcements_edited_record.to_dict()
            if hasattr(announcements_edited_record, "to_dict")
            else vars(announcements_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"announcements_edited_record": announcements_edited_record},
    }
    return res


async def get_announcements(db: Session):

    query = db.query(models.Announcements)

    announcements_all = query.all()
    announcements_all = (
        [new_data.to_dict() for new_data in announcements_all]
        if announcements_all
        else announcements_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"announcements_all": announcements_all},
    }
    return res


async def delete_assets_id(db: Session, id: int):

    query = db.query(models.Assets)
    query = query.filter(and_(models.Assets.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        assets_deleted = record_to_delete.to_dict()
    else:
        assets_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_deleted": assets_deleted},
    }
    return res


async def get_employees(db: Session):

    query = db.query(models.Employees)

    employees_all = query.all()
    employees_all = (
        [new_data.to_dict() for new_data in employees_all]
        if employees_all
        else employees_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_all": employees_all},
    }
    return res


async def get_attendance_id(db: Session, id: int):

    query = db.query(models.Attendance)
    query = query.filter(and_(models.Attendance.id == id))

    attendance_one = query.first()

    attendance_one = (
        (
            attendance_one.to_dict()
            if hasattr(attendance_one, "to_dict")
            else vars(attendance_one)
        )
        if attendance_one
        else attendance_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"attendance_one": attendance_one},
    }
    return res


async def post_announcements(db: Session, raw_data: schemas.PostAnnouncements):
    title: str = raw_data.title
    description: str = raw_data.description
    category: str = raw_data.category
    visibility: str = raw_data.visibility
    created_by_user_id: int = raw_data.created_by_user_id
    created_on: str = raw_data.created_on
    valid_till: datetime.date = raw_data.valid_till

    record_to_be_added = {
        "title": title,
        "category": category,
        "created_on": created_on,
        "valid_till": valid_till,
        "visibility": visibility,
        "description": description,
        "created_by_user_id": created_by_user_id,
    }
    new_announcements = models.Announcements(**record_to_be_added)
    db.add(new_announcements)
    db.commit()
    db.refresh(new_announcements)
    announcements_inserted_record = new_announcements.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"announcements_inserted_record": announcements_inserted_record},
    }
    return res


async def delete_announcements_id(db: Session, id: int):

    query = db.query(models.Announcements)
    query = query.filter(and_(models.Announcements.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        announcements_deleted = record_to_delete.to_dict()
    else:
        announcements_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"announcements_deleted": announcements_deleted},
    }
    return res


async def get_assets(db: Session):

    query = db.query(models.Assets)

    assets_all = query.all()
    assets_all = (
        [new_data.to_dict() for new_data in assets_all] if assets_all else assets_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_all": assets_all},
    }
    return res


async def get_documents_id(db: Session, id: int):

    query = db.query(models.Documents)
    query = query.filter(and_(models.Documents.id == id))

    documents_one = query.first()

    documents_one = (
        (
            documents_one.to_dict()
            if hasattr(documents_one, "to_dict")
            else vars(documents_one)
        )
        if documents_one
        else documents_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_one": documents_one},
    }
    return res


async def delete_leave_requests_id(db: Session, id: int):

    query = db.query(models.LeaveRequests)
    query = query.filter(and_(models.LeaveRequests.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        leave_requests_deleted = record_to_delete.to_dict()
    else:
        leave_requests_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_requests_deleted": leave_requests_deleted},
    }
    return res


async def get_documents(db: Session):

    query = db.query(models.Documents)

    documents_all = query.all()
    documents_all = (
        [new_data.to_dict() for new_data in documents_all]
        if documents_all
        else documents_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_all": documents_all},
    }
    return res


async def get_assets_id(db: Session, id: int):

    query = db.query(models.Assets)
    query = query.filter(and_(models.Assets.id == id))

    assets_one = query.first()

    assets_one = (
        (assets_one.to_dict() if hasattr(assets_one, "to_dict") else vars(assets_one))
        if assets_one
        else assets_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_one": assets_one},
    }
    return res


async def post_leave_balances(db: Session, raw_data: schemas.PostLeaveBalances):
    employee_id: int = raw_data.employee_id
    leave_type_id: int = raw_data.leave_type_id
    year: int = raw_data.year
    opening_balance: float = raw_data.opening_balance
    availed: float = raw_data.availed
    remaining: float = raw_data.remaining
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "year": year,
        "availed": availed,
        "remaining": remaining,
        "updated_at": updated_at,
        "employee_id": employee_id,
        "leave_type_id": leave_type_id,
        "opening_balance": opening_balance,
    }
    new_leave_balances = models.LeaveBalances(**record_to_be_added)
    db.add(new_leave_balances)
    db.commit()
    db.refresh(new_leave_balances)
    leave_balances_inserted_record = new_leave_balances.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_balances_inserted_record": leave_balances_inserted_record},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def delete_documents_id(db: Session, id: int):

    query = db.query(models.Documents)
    query = query.filter(and_(models.Documents.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        documents_deleted = record_to_delete.to_dict()
    else:
        documents_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"documents_deleted": documents_deleted},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_leave_types(db: Session):

    query = db.query(models.LeaveTypes)

    leave_types_all = query.all()
    leave_types_all = (
        [new_data.to_dict() for new_data in leave_types_all]
        if leave_types_all
        else leave_types_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_types_all": leave_types_all},
    }
    return res


async def get_leave_balances_id(db: Session, id: int):

    query = db.query(models.LeaveBalances)
    query = query.filter(and_(models.LeaveBalances.id == id))

    leave_balances_one = query.first()

    leave_balances_one = (
        (
            leave_balances_one.to_dict()
            if hasattr(leave_balances_one, "to_dict")
            else vars(leave_balances_one)
        )
        if leave_balances_one
        else leave_balances_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_balances_one": leave_balances_one},
    }
    return res


async def get_leave_types_id(db: Session, id: int):

    query = db.query(models.LeaveTypes)
    query = query.filter(and_(models.LeaveTypes.id == id))

    leave_types_one = query.first()

    leave_types_one = (
        (
            leave_types_one.to_dict()
            if hasattr(leave_types_one, "to_dict")
            else vars(leave_types_one)
        )
        if leave_types_one
        else leave_types_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_types_one": leave_types_one},
    }
    return res


async def put_assets_id(db: Session, raw_data: schemas.PutAssetsId):
    id: int = raw_data.id
    asset_tag: str = raw_data.asset_tag
    asset_type: str = raw_data.asset_type
    serial_number: str = raw_data.serial_number
    assigned_to_employee_id: int = raw_data.assigned_to_employee_id
    issued_on: datetime.date = raw_data.issued_on
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Assets)
    query = query.filter(and_(models.Assets.id == id))
    assets_edited_record = query.first()

    if assets_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "asset_tag": asset_tag,
            "issued_on": issued_on,
            "asset_type": asset_type,
            "created_at": created_at,
            "serial_number": serial_number,
            "assigned_to_employee_id": assigned_to_employee_id,
        }.items():
            setattr(assets_edited_record, key, value)

        db.commit()
        db.refresh(assets_edited_record)

        assets_edited_record = (
            assets_edited_record.to_dict()
            if hasattr(assets_edited_record, "to_dict")
            else vars(assets_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"assets_edited_record": assets_edited_record},
    }
    return res


async def get_exit_processes_id(db: Session, id: int):

    query = db.query(models.ExitProcesses)
    query = query.filter(and_(models.ExitProcesses.id == id))

    exit_processes_one = query.first()

    exit_processes_one = (
        (
            exit_processes_one.to_dict()
            if hasattr(exit_processes_one, "to_dict")
            else vars(exit_processes_one)
        )
        if exit_processes_one
        else exit_processes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"exit_processes_one": exit_processes_one},
    }
    return res


async def post_exit_processes(db: Session, raw_data: schemas.PostExitProcesses):
    employee_id: int = raw_data.employee_id
    last_working_date: datetime.date = convert_to_datetime(raw_data.last_working_date)
    exit_reason: str = raw_data.exit_reason
    clearance_status: str = raw_data.clearance_status
    assets_cleared: int = raw_data.assets_cleared
    documents_cleared: int = raw_data.documents_cleared
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "created_at": created_at,
        "employee_id": employee_id,
        "exit_reason": exit_reason,
        "assets_cleared": assets_cleared,
        "clearance_status": clearance_status,
        "documents_cleared": documents_cleared,
        "last_working_date": last_working_date,
    }
    new_exit_processes = models.ExitProcesses(**record_to_be_added)
    db.add(new_exit_processes)
    db.commit()
    db.refresh(new_exit_processes)
    exit_processes_inserted_record = new_exit_processes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"exit_processes_inserted_record": exit_processes_inserted_record},
    }
    return res


async def put_leave_types_id(db: Session, raw_data: schemas.PutLeaveTypesId):
    id: int = raw_data.id
    name: str = raw_data.name
    annual_quota: int = raw_data.annual_quota
    is_paid: int = raw_data.is_paid
    requires_document: int = raw_data.requires_document
    is_active: int = raw_data.is_active
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.LeaveTypes)
    query = query.filter(and_(models.LeaveTypes.id == id))
    leave_types_edited_record = query.first()

    if leave_types_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "is_paid": is_paid,
            "is_active": is_active,
            "created_at": created_at,
            "annual_quota": annual_quota,
            "requires_document": requires_document,
        }.items():
            setattr(leave_types_edited_record, key, value)

        db.commit()
        db.refresh(leave_types_edited_record)

        leave_types_edited_record = (
            leave_types_edited_record.to_dict()
            if hasattr(leave_types_edited_record, "to_dict")
            else vars(leave_types_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_types_edited_record": leave_types_edited_record},
    }
    return res


async def get_announcements_id(db: Session, id: int):

    query = db.query(models.Announcements)
    query = query.filter(and_(models.Announcements.id == id))

    announcements_one = query.first()

    announcements_one = (
        (
            announcements_one.to_dict()
            if hasattr(announcements_one, "to_dict")
            else vars(announcements_one)
        )
        if announcements_one
        else announcements_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"announcements_one": announcements_one},
    }
    return res


async def get_employees_id(db: Session, id: int):

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.id == id))

    employees_one = query.first()

    employees_one = (
        (
            employees_one.to_dict()
            if hasattr(employees_one, "to_dict")
            else vars(employees_one)
        )
        if employees_one
        else employees_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_one": employees_one},
    }
    return res


async def delete_leave_balances_id(db: Session, id: int):

    query = db.query(models.LeaveBalances)
    query = query.filter(and_(models.LeaveBalances.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        leave_balances_deleted = record_to_delete.to_dict()
    else:
        leave_balances_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leave_balances_deleted": leave_balances_deleted},
    }
    return res


async def delete_exit_processes_id(db: Session, id: int):

    query = db.query(models.ExitProcesses)
    query = query.filter(and_(models.ExitProcesses.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        exit_processes_deleted = record_to_delete.to_dict()
    else:
        exit_processes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"exit_processes_deleted": exit_processes_deleted},
    }
    return res


async def delete_employees_id(db: Session, id: int):

    query = db.query(models.Employees)
    query = query.filter(and_(models.Employees.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        employees_deleted = record_to_delete.to_dict()
    else:
        employees_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"employees_deleted": employees_deleted},
    }
    return res
