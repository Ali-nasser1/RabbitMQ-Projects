import pika

connection_parameters = pika.ConnectionParameters('localhost')
connection = pika.BlockingConnection(connection_parameters)
channel = connection.channel()

channel.queue_declare(queue='letterbox')

channel.basic_publish(exchange='', routing_key='letterbox', body='Hello World!')

print(" [x] Sent 'Hello World!'")

connection.close()
