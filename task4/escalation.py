
def should_escalate(context, confidence_score, sentiment_score, intent):

    if intent == "service_cancellation":
        return True,"service_cancellation"

    if confidence_score < 0.65:
        return True,"low_confidence"

    if sentiment_score < -0.6:
        return True,"angry_customer"

    if context.tickets:
        history=context.tickets.get("complaints",[])
        if history.count(intent) >= 3:
            return True,"repeat_complaint"

    if context.crm and context.crm.get("vip") and context.billing:
        if context.billing.get("status")=="overdue":
            return True,"vip_overdue"

    if not context.data_complete and confidence_score < 0.80:
        return True,"incomplete_data"

    return False,"ai_can_handle"
