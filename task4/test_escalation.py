from escalation import should_escalate


class MockContext:
    def __init__(self, crm=None, billing=None, tickets=None, data_complete=True):
        self.crm = crm
        self.billing = billing
        self.tickets = tickets
        self.data_complete = data_complete


def test_low_confidence():
    """Escalate when confidence < 0.65"""
    context = MockContext()
    assert should_escalate(context, 0.5, 0.1, "billing_issue") == (True, "low_confidence")


def test_angry_customer():
    """Escalate when sentiment < -0.6"""
    context = MockContext()
    assert should_escalate(context, 0.9, -0.8, "billing_issue") == (True, "angry_customer")


def test_repeat_complaint():
    """Escalate when same complaint occurs 3 times"""
    context = MockContext(tickets={"complaints": ["internet", "internet", "internet"]})
    assert should_escalate(context, 0.9, 0.1, "internet") == (True, "repeat_complaint")


def test_service_cancellation():
    """Always escalate for service cancellation"""
    context = MockContext()
    assert should_escalate(context, 0.9, 0.1, "service_cancellation") == (True, "service_cancellation")


def test_vip_overdue():
    """VIP customer with overdue billing should escalate"""
    context = MockContext(
        crm={"vip": True},
        billing={"status": "overdue"},
        tickets={}
    )
    assert should_escalate(context, 0.9, 0.1, "billing_issue") == (True, "vip_overdue")


def test_incomplete_data():
    """Escalate if data incomplete and confidence < 0.80"""
    context = MockContext(data_complete=False)
    assert should_escalate(context, 0.7, 0.1, "billing_issue") == (True, "incomplete_data")


def test_ai_can_handle():
    """Normal case where AI can handle the issue"""
    context = MockContext(
        crm={"vip": False},
        billing={"status": "paid"},
        tickets={"complaints": ["slow internet"]}
    )
    assert should_escalate(context, 0.9, 0.1, "internet_issue") == (False, "ai_can_handle")


def test_boundary_confidence():
    """Edge case: exactly 0.65 should NOT escalate"""
    context = MockContext()
    assert should_escalate(context, 0.65, 0.1, "billing_issue") == (False, "ai_can_handle")