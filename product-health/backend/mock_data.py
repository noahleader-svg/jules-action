from models import Launch, LaunchDetail, TargetCustomers, CustomerValue, CustomerPain, GoogleValue, EffortToAdopt

def generate_mock_data() -> list[Launch]:
    return [
        Launch(
            id="1",
            detail=LaunchDetail(
                name="Search Budgets",
                is_p0=True,
                type="new feature",
                date="1/15/26",
                status="beta",
                readiness_link="Readiness Contract"
            ),
            target=TargetCustomers(tam_percentage=17, sector="All (70%)"),
            customer_value=CustomerValue(uplift_l90d=1, rev_uplift=17, churn_risk="Low"),
            customer_pain=CustomerPain(contact_rate=5, escalation_rate=3),
            google_value=GoogleValue(rev_uplift="+20%", uplift_variance="Low", dev_cost="High"),
            effort=EffortToAdopt(win_rate=45, time_to_implement="7d")
        ),
        Launch(
            id="2",
            detail=LaunchDetail(
                name="Holistic Budget Opti.",
                is_p0=False,
                type="new feature",
                date="1/15/26",
                status="beta",
                readiness_link="Readiness Contract"
            ),
            target=TargetCustomers(tam_percentage=50, sector="GCS (40%)"),
            customer_value=CustomerValue(uplift_l90d=0, rev_uplift=8, churn_risk="Med"),
            customer_pain=CustomerPain(contact_rate=10, escalation_rate=1),
            google_value=GoogleValue(rev_uplift="TBC", uplift_variance="TBC", dev_cost="Med"),
            effort=EffortToAdopt(win_rate=10, time_to_implement="30d")
        ),
        Launch(
            id="3",
            detail=LaunchDetail(
                name="Monthly Budgets",
                is_p0=False,
                type="major experiment",
                date="7/9/26",
                status="gen avail",
                readiness_link="Readiness Contract"
            ),
            target=TargetCustomers(tam_percentage=100, sector="LCS-IS (100%)"),
            customer_value=CustomerValue(uplift_l90d=10, rev_uplift=3, churn_risk="Low"),
            customer_pain=CustomerPain(contact_rate=10, escalation_rate=1),
            google_value=GoogleValue(rev_uplift="TBC", uplift_variance="TBC", dev_cost="Low"),
            effort=EffortToAdopt(win_rate=25, time_to_implement="14d")
        ),
        Launch(
            id="4",
            detail=LaunchDetail(
                name="Search Bid Targ.",
                is_p0=True,
                type="new feature",
                date="1/15/26",
                status="beta",
                readiness_link="Readiness Contract"
            ),
            target=TargetCustomers(tam_percentage=80, sector="All (80%)"),
            customer_value=CustomerValue(uplift_l90d=15, rev_uplift=10, churn_risk="Low"),
            customer_pain=CustomerPain(contact_rate=6, escalation_rate=2),
            google_value=GoogleValue(rev_uplift="13%", uplift_variance="Med", dev_cost="High"),
            effort=EffortToAdopt(win_rate=30, time_to_implement="10d")
        ),
        Launch(
            id="5",
            detail=LaunchDetail(
                name="Target Loosening",
                is_p0=False,
                type="major experiment",
                date="6/26/26",
                status="beta",
                readiness_link="Readiness Contract"
            ),
            target=TargetCustomers(tam_percentage=50, sector="LCS-Retail"),
            customer_value=CustomerValue(uplift_l90d=1, rev_uplift=10, churn_risk="High"),
            customer_pain=CustomerPain(contact_rate=20, escalation_rate=5),
            google_value=GoogleValue(rev_uplift="TBC", uplift_variance="TBC", dev_cost="Low"),
            effort=EffortToAdopt(win_rate=10, time_to_implement="83d")
        ),
    ]
