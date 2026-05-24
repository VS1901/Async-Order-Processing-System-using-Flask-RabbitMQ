#importing libraries
import sqlite3
import json
import pika
import time
import threading 
import requests 
from flask import Flask, request, jsonify
from config import DB_FILE, RABBIT_QUEUE, RABBIT_SERVER

app = Flask(__name__)

@app.route("/order", methods = ["POST"])
def place_order():
    req_data = request.get_json() 
    
    # .get() return None if the key doesn't exist
    item_name = req_data.get("item") if req_data else None
    if not item_name:
       return jsonify({'error': 'item is required'}),400
    
    #save item to local SQLite database with a status pending
    con = sqlite3.connect(DB_FILE)
    cur = con.cursor()
    cur.execute("insert into items(item,status) values (?,'pending')",(item_name,))

    #The consumer will knows which database row to update
    item_id = cur.lastrowid
    
    #save the changes
    con.commit()
    
    #RabbitMQ processing 
    mq_con = pika.BlockingConnection(pika.ConnectionParameters(RABBIT_SERVER))
    ch=mq_con.channel()
    ch.queue_declare(queue=RABBIT_QUEUE, durable=True)

    #send id & item name in json format to queue
    msg_payload = {'id': item_id, 'item':item_name}
    ch.basic_publish(exchange='',routing_key=RABBIT_QUEUE,body=json.dumps(msg_payload))
    mq_con.close()

    #view the contents of database
    cur.execute("SELECT * FROM items")
    rows = cur.fetchall()
    print(f"Database now contains: {rows}")

    # Close connection once we view the database
    con.close()
    
    #return the message with status 202
    return jsonify({"message": "item accepted successfully!"}),202  

#creating concurrent process
@app.route("/process-concurrent", methods=["GET"])
def run_concurrent():
    delay = request.args.get("delay_value", "1")
    
    # We'll collect the threads here
    threads = []
    start = time.time()
    
    # Fire off 5 threads
    for i in range(5):
        t = threading.Thread(target=lambda: requests.get(f"https://httpbin.org/delay/{delay}"))
        t.start()
        threads.append(t)
    
    # Wait for them all to finish
    for t in threads:
        t.join()
        
    duration = time.time() - start
    return jsonify({"time_taken": round(duration, 2)}), 200

if __name__ =='__main__':
  app.run(debug=True,port = 8000)  
