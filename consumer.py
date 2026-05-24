import sqlite3
import json
import pika
from config import DB_FILE, RABBIT_QUEUE ,RABBIT_SERVER

def process_func(ch,method, _ ,body):
   
   #converts json msg to dictionary
    data= json.loads(body)

   #connect database
    con = sqlite3.connect(DB_FILE)
    cur = con.cursor()
    cur.execute("update items set status = 'completed' where id=?",(data["id"],))
    con.commit()

    print(f"Status of item {data['id']} is completed.")
    
    #to view database contents after completed
    cur.execute("SELECT * FROM items")
    rows = cur.fetchall()
    print(f"Database now contains: {rows}")

    #close connection
    con.close()

    # tell rabbitmq message processed
    ch.basic_ack(delivery_tag=method.delivery_tag)

# rabbitmq connection
mq_con = pika.BlockingConnection(pika.ConnectionParameters(RABBIT_SERVER))
ch = mq_con.channel()

# create queue
ch.queue_declare(queue=RABBIT_QUEUE, durable=True)
print('Waiting for the response...')
  
# start consuming messages
ch.basic_consume(queue=RABBIT_QUEUE,on_message_callback=process_func)
ch.start_consuming()

