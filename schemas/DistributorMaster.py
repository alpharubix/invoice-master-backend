from beanie import Document
from datetime import datetime,date
from typing import Optional
from pydantic import Field

class DistributorMaster(Document):
    anchor:str
    date_received:Optional[date]=None
    enrollment_date:Optional[date]=None

    distributor_code:int
    distributor_name:str

    cfa_name:Optional[str]=None
    region : Optional[str]=None
    division : Optional[str]=None

    city:Optional[str]=None
    state:Optional[str]=None
    pincode:Optional[str]=None

    distribution_type: Optional[str] = None
    leap_non_leap: Optional[str] = None

    email: Optional[str] = None
    mobile_number: Optional[str] = None
    phone_number: Optional[str] = None

    gst_number: Optional[str] = None
    pan_number: Optional[str] = None

    sales_month_1: Optional[float] = None
    sales_month_2: Optional[float] = None
    sales_month_3: Optional[float] = None
    sales_month_4: Optional[float] = None
    sales_month_5: Optional[float] = None
    sales_month_6: Optional[float] = None
    sales_month_7: Optional[float] = None
    sales_month_8: Optional[float] = None
    sales_month_9: Optional[float] = None
    sales_month_10: Optional[float] = None
    sales_month_11: Optional[float] = None
    sales_month_12: Optional[float] = None

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Settings:
        name = "distributor_master"