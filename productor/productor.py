import pika
import json
import time

def enviar_mensajes():
    connection = pika.BlockingConnection(pika.ConnectionParameters('rabbitmq'))
    channel = connection.channel()
    
    # Declarar exchanges
    channel.exchange_declare(exchange='alertas_direct', exchange_type='direct')
    channel.exchange_declare(exchange='alertas_topic', exchange_type='topic')
    channel.exchange_declare(exchange='alertas_fanout', exchange_type='fanout')

    mensaje = {"evento": "Alerta de seguridad", "nivel": "CRITICO"}
    
    channel.basic_publish(exchange='alertas_direct', routing_key='critico.ddos', body=json.dumps(mensaje))
    channel.basic_publish(exchange='alertas_topic', routing_key='seguridad.red.escaneo', body=json.dumps(mensaje))
    channel.basic_publish(exchange='alertas_fanout', routing_key='', body=json.dumps(mensaje))
    
    connection.close()

if __name__ == '__main__':
    time.sleep(10) # Esperar a que RabbitMQ inicie
    enviar_mensajes()