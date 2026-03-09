
import asyncio
from dataclasses import dataclass
from openai import AsyncOpenAI

client = AsyncOpenAI()

@dataclass
class MessageResponse:
    response_text: str
    confidence: float
    suggested_action: str
    channel_formatted_response: str
    error: str | None

SYSTEM_PROMPT = """
You are an AI telecom support agent for an internet service provider.
Help customers with billing issues, internet outages, plan upgrades, and complaints.
Voice responses must be under 2 sentences.
Chat responses can be slightly longer but concise.
"""

async def handle_message(customer_message: str, customer_id: str, channel: str):

    if not customer_message.strip():
        return MessageResponse("",0.0,"none","", "Empty message")

    try:
        response = await asyncio.wait_for(
            client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role":"system","content":SYSTEM_PROMPT},
                    {"role":"user","content":customer_message}
                ]
            ),
            timeout=10
        )

        text = response.choices[0].message.content

        formatted = text if channel != "voice" else text[:150]

        return MessageResponse(
            text,
            0.9,
            "respond_to_customer",
            formatted,
            None
        )

    except asyncio.TimeoutError:
        return MessageResponse("",0.0,"retry","", "API timeout")

    except Exception as e:
        return MessageResponse("",0.0,"error","", str(e))
