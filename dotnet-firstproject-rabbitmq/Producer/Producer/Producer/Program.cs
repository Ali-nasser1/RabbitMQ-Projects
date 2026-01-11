using System;
using System.Text;
using RabbitMQ.Client;

var factory = new ConnectionFactory() { HostName = "localhost" };

var connection = factory.CreateConnection();

var channel = connection.CreateModel();

channel.QueueDeclare(queue: "letterbox", 
                    durable: false, 
                    exclusive: false, 
                    autoDelete: false, 
                    arguments: null);

var message = "This is a message from the producer";
var body = Encoding.UTF8.GetBytes(message);

channel.BasicPublish(exchange: "", routingKey: "letterbox", basicProperties: null, body: body);

Console.WriteLine("Message sent: {0}", message);

channel.Close();
connection.Close();

