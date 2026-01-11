import pika

def callback(ch, method, properties, body):
    print(f"Received {body}")

connection_parameters = pika.ConnectionParameters('localhost')
connection = pika.BlockingConnection(connection_parameters)

channel = connection.channel()
channel.queue_declare(queue='letterbox')

channel.basic_consume(queue='letterbox', auto_ack=True, on_message_callback=callback)

print('Starting to consume messages...')
channel.start_consuming()