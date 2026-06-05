from flask import Flask, jsonify
import pika, sqlite3, threading, json

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('alertas.db')
    conn.execute('CREATE TABLE IF NOT EXISTS alertas (id INTEGER PRIMARY KEY, msg TEXT)')
    conn.commit()
    conn.close()

@app.route('/alertas', methods=['GET'])
def get_alertas():
    conn = sqlite3.connect('alertas.db')
    cursor = conn.execute("SELECT * FROM alertas")
    data = [{"id": row[0], "contenido": json.loads(row[1])} for row in cursor.fetchall()]
    conn.close()
    return jsonify(data)

def consumir():
    connection = pika.BlockingConnection(pika.ConnectionParameters('rabbitmq'))
    channel = connection.channel()
    channel.queue_declare(queue='q_auditoria_general')
    
    def callback(ch, method, props, body):
        db = sqlite3.connect('alertas.db')
        db.execute("INSERT INTO alertas (msg) VALUES (?)", (body.decode(),))
        db.commit()
        db.close()
        
    channel.basic_consume(queue='q_auditoria_general', on_message_callback=callback, auto_ack=True)
    channel.start_consuming()

if __name__ == '__main__':
    init_db()
    threading.Thread(target=consumir, daemon=True).start()
    app.run(host='0.0.0.0', port=5000)