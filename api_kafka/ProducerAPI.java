# ProducerAPI.py
# Demonstração de envio de mensagens para Kafka
# Para rodar de verdade, seria necessário ter um broker Kafka ativo em localhost:9092

import json

# Simulação do produtor Kafka
class DemoKafkaProducer:
    def send(self, topic, value):
        print(f"[Simulação] Mensagem enviada para o tópico '{topic}': {value}")

    def flush(self):
        print("[Simulação] Flush concluído.")

# Criando o produtor simulado
producer = DemoKafkaProducer()

# Exemplo de envio de mensagem
message = {"location": "intersection-1", "speed": 45}
producer.send('meu-topico', value=message)
producer.flush()

print("Mensagem enviada com sucesso! (simulada)")
