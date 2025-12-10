from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    linked_employee_id = Column(Integer, primary_key=False )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Employees(Base):
    __tablename__ = 'employees'
    id = Column(Integer, primary_key=True, autoincrement=True )
    employee_code = Column(String, primary_key=False )
    first_name = Column(String, primary_key=False )
    last_name = Column(String, primary_key=False )
    official_email = Column(String, primary_key=False )
    reporting_manager_id = Column(Integer, primary_key=False )
    department = Column(String, primary_key=False )
    status = Column(String, primary_key=False )


class LeaveTypes(Base):
    __tablename__ = 'leave_types'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    annual_quota = Column(Integer, primary_key=False )
    is_paid = Column(Integer, primary_key=False )
    requires_document = Column(Integer, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class LeaveRequests(Base):
    __tablename__ = 'leave_requests'
    id = Column(Integer, primary_key=True, autoincrement=True )
    employee_id = Column(Integer, primary_key=False )
    leave_type_id = Column(Integer, primary_key=False )
    start_date = Column(Date, primary_key=False )
    total_days = Column(Float, primary_key=False )
    reason = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    manager_id = Column(Integer, primary_key=False )


class Announcements(Base):
    __tablename__ = 'announcements'
    id = Column(Integer, primary_key=True, autoincrement=True )
    title = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    category = Column(String, primary_key=False )
    visibility = Column(String, primary_key=False )
    created_by_user_id = Column(Integer, primary_key=False )
    created_on = Column(DateTime, primary_key=False )
    valid_till = Column(Date, primary_key=False )


class Assets(Base):
    __tablename__ = 'assets'
    id = Column(Integer, primary_key=True, autoincrement=True )
    asset_tag = Column(String, primary_key=False )
    asset_type = Column(String, primary_key=False )
    serial_number = Column(String, primary_key=False )
    assigned_to_employee_id = Column(Integer, primary_key=False )
    issued_on = Column(Date, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Attendance(Base):
    __tablename__ = 'attendance'
    id = Column(Integer, primary_key=True, autoincrement=True )
    employee_id = Column(Integer, primary_key=False )
    date = Column(Date, primary_key=False )
    check_in_time = Column(DateTime, primary_key=False )
    check_out_time = Column(DateTime, primary_key=False )
    work_hours = Column(Float, primary_key=False )
    attendance_status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class LeaveBalances(Base):
    __tablename__ = 'leave_balances'
    id = Column(Integer, primary_key=True, autoincrement=True )
    employee_id = Column(Integer, primary_key=False )
    leave_type_id = Column(Integer, primary_key=False )
    year = Column(Integer, primary_key=False )
    opening_balance = Column(Float, primary_key=False )
    availed = Column(Float, primary_key=False )
    remaining = Column(Float, primary_key=False )
    updated_at = Column(DateTime, primary_key=False )


class Documents(Base):
    __tablename__ = 'documents'
    id = Column(Integer, primary_key=True, autoincrement=True )
    employee_id = Column(Integer, primary_key=False )
    document_type = Column(String, primary_key=False )
    file_url = Column(String, primary_key=False )
    uploaded_by_user_id = Column(Integer, primary_key=False )
    is_confidential = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class ExitProcesses(Base):
    __tablename__ = 'exit_processes'
    id = Column(Integer, primary_key=True, autoincrement=True )
    employee_id = Column(Integer, primary_key=False )
    last_working_date = Column(Date, primary_key=False )
    exit_reason = Column(String, primary_key=False )
    clearance_status = Column(String, primary_key=False )
    assets_cleared = Column(Integer, primary_key=False )
    documents_cleared = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


