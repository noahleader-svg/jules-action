export interface LaunchDetail {
  name: string;
  is_p0: boolean;
  type: string;
  date: string;
  status: string;
  readiness_link: string;
}

export interface TargetCustomers {
  tam_percentage: number;
  sector: string;
}

export interface CustomerValue {
  uplift_l90d: number;
  rev_uplift: number;
  churn_risk: string;
}

export interface CustomerPain {
  contact_rate: number;
  escalation_rate: number;
}

export interface GoogleValue {
  rev_uplift: string;
  uplift_variance: string;
  dev_cost: string;
}

export interface EffortToAdopt {
  win_rate: number;
  time_to_implement: string;
}

export interface Launch {
  id: string;
  detail: LaunchDetail;
  target: TargetCustomers;
  customer_value: CustomerValue;
  customer_pain: CustomerPain;
  google_value: GoogleValue;
  effort: EffortToAdopt;
}
