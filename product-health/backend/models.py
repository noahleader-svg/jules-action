from pydantic import BaseModel
from typing import List, Optional

class LaunchDetail(BaseModel):
    name: str
    is_p0: bool
    type: str  # e.g., "new feature", "major experiment"
    date: str  # e.g., "1/15/26"
    status: str  # e.g., "beta", "gen avail"
    readiness_link: str

class TargetCustomers(BaseModel):
    tam_percentage: int
    sector: str  # e.g., "All (70%)"

class CustomerValue(BaseModel):
    uplift_l90d: int  # percentage
    rev_uplift: int   # percentage
    churn_risk: str   # "Low", "Med", "High"

class CustomerPain(BaseModel):
    contact_rate: int # percentage
    escalation_rate: int # percentage

class GoogleValue(BaseModel):
    rev_uplift: str # "+20%" or "TBC"
    uplift_variance: str # "Low", "Med", "High", "TBC"
    dev_cost: str # "Low", "Med", "High"

class EffortToAdopt(BaseModel):
    win_rate: int # percentage
    time_to_implement: str # "7d"

class Launch(BaseModel):
    id: str
    detail: LaunchDetail
    target: TargetCustomers
    customer_value: CustomerValue
    customer_pain: CustomerPain
    google_value: GoogleValue
    effort: EffortToAdopt
