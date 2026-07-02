# src/infrastructure/consumer.py
import aio_pika
import asyncio

async def consume():
    connection = await aio_pika.connect_robust("amqp://guest:guest@localhost/")
    channel = await connection.channel()
    queue = await channel.declare_queue("task_events")
    
    async with queue.iterator() as queue_iter:
        async for message in queue_iter:
            async with message.process():
                print(f"Консюмер получил событие: {message.body.decode()}")

if __name__ == "__main__":
    asyncio.run(consume())