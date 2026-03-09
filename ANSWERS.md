Q1: Partial Transcripts vs Final Transcript

When the speech-to-text (STT) system sends partial transcripts every 200ms, querying the database for every partial update would create unnecessary load and slow down the system. Instead, a better approach is to perform lightweight intent detection on the partial transcripts while delaying expensive operations like database queries until the intent becomes clearer or the customer finishes speaking.

For example, the system can continuously analyze the partial text for keywords such as “cancel my service”, “internet not working”, or “payment issue”. If the intent confidence becomes high early in the conversation, the system can begin fetching relevant customer data (CRM, billing, ticket history) in the background. This allows the AI system to prepare information before the user finishes speaking, reducing response latency.

However, if the intent is still unclear, the system should wait until the final transcript is received before querying backend services. This prevents unnecessary queries and protects the database from excessive load.

The tradeoff in this design is increased system complexity because the system must track evolving transcripts and maintain temporary intent states. However, the benefit is improved responsiveness and better scalability, which are critical for real-time telecom support systems.

Q2: Risks of Auto-Adding CSAT ≥ 4 Resolutions

Automatically adding resolutions with CSAT scores greater than or equal to 4 into the knowledge base can introduce several long-term risks if not properly controlled.

One potential issue is the introduction of incorrect or overly specific solutions. A customer may give a high satisfaction score even if the solution only worked for their particular case. Over time, these misleading solutions may accumulate in the knowledge base and cause the AI system to provide incorrect responses to other customers. To prevent this, every candidate solution should first pass a validation process such as automated testing, similarity checking, or manual review by support engineers before being permanently added.

Another risk is outdated information. Telecom systems, billing policies, and troubleshooting procedures change frequently. If old solutions remain in the knowledge base indefinitely, the AI may give customers outdated instructions. To mitigate this, each knowledge base entry should have a review cycle. For example, entries older than 90 days could be flagged for review or automatically archived if they are no longer validated.

Combining validation mechanisms and periodic reviews helps maintain a high-quality and reliable knowledge base over time.

Q3: Handling an Angry Customer Requesting Cancellation

When a customer says, “I've been without internet for 4 days, I called 3 times already, your company is useless and I want to cancel right now,” the AI system must first analyze both intent and sentiment. The system would detect extremely negative sentiment and identify the intent as service cancellation combined with a service outage complaint.

Next, the escalation engine evaluates the situation. Several escalation rules are triggered: the sentiment score is very negative, the customer mentions repeated calls, and the intent is service cancellation. Since service cancellation always requires escalation, the system immediately routes the request to a human support agent.

Before transferring the call, the AI should acknowledge the customer's frustration and respond empathetically. For example:
“I’m really sorry you’ve had to deal with internet issues for several days. I understand how frustrating that must be. Let me connect you with a support specialist who can resolve this immediately.”

Meanwhile, the AI prepares a context package for the human agent. This includes the customer’s account information, recent ticket history, detected intent, sentiment score, and any relevant technical diagnostics. Providing this context ensures the human agent can address the issue quickly without asking the customer to repeat their problem.

Q4: Most Important Improvement

One of the most impactful improvements to this system would be the introduction of a real-time customer context aggregation layer. Currently, the system retrieves customer data from multiple services such as CRM, billing, and ticket history whenever a request is made. These services may respond at different speeds or sometimes fail, which can increase latency and reduce reliability.

A context aggregation service would periodically collect and cache essential customer information in a fast in-memory store such as Redis. When a customer contacts support, the AI can immediately access this cached data instead of waiting for multiple backend queries. This significantly reduces response times and ensures that the AI system has consistent information during the interaction.

To measure the effectiveness of this improvement, we can track metrics such as average response latency, escalation handling time, and customer satisfaction scores. If the feature is successful, we should observe faster AI responses, fewer delays in retrieving customer data, and improved customer satisfaction.