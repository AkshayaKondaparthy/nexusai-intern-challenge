
import asyncio, random, time
from dataclasses import dataclass

@dataclass
class CustomerContext:
    crm: dict | None
    billing: dict | None
    tickets: dict | None
    data_complete: bool
    fetch_time_ms: float

async def fetch_crm(phone):
    await asyncio.sleep(random.uniform(0.2,0.4))
    return {"phone":phone,"vip":random.choice([True,False])}

async def fetch_billing(phone):
    await asyncio.sleep(random.uniform(0.15,0.35))
    if random.random() < 0.1:
        raise TimeoutError("Billing timeout")
    return {"status":random.choice(["paid","overdue"])}

async def fetch_tickets(phone):
    await asyncio.sleep(random.uniform(0.1,0.3))
    return {"complaints":["slow internet","billing issue"]}

async def fetch_sequential(phone):
    start=time.time()
    crm=await fetch_crm(phone)
    billing=await fetch_billing(phone)
    tickets=await fetch_tickets(phone)
    end=time.time()
    print("Sequential time:",(end-start)*1000)
    return crm,billing,tickets

async def fetch_parallel(phone):
    start=time.time()

    results = await asyncio.gather(
        fetch_crm(phone),
        fetch_billing(phone),
        fetch_tickets(phone),
        return_exceptions=True
    )

    crm,billing,tickets=results

    if isinstance(billing,Exception):
        billing=None

    data_complete = all([crm,billing,tickets])
    end=time.time()

    return CustomerContext(
        crm,billing,tickets,data_complete,(end-start)*1000
    )
async def main():

    phone = "9876543210"

    print("Running sequential fetch...")
    await fetch_sequential(phone)

    print("\nRunning parallel fetch...")
    context = await fetch_parallel(phone)

    print("\nParallel Result:")
    print(context)


if __name__ == "__main__":
    asyncio.run(main())
    