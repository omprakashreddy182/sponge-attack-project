import tensorflow as tf
import numpy as np
import time

from sponge_attack import add_trigger
from anomaly_detection import detect_anomaly
from dynamic_routing import dynamic_route

from tensorflow.keras.datasets import mnist

model = tf.keras.models.load_model('models/men_model.h5')

(_, _), (x_test, y_test) = mnist.load_data()

x_test = x_test.reshape(-1,28,28,1)/255.0

sample = x_test[0]

poisoned_sample = add_trigger(sample)

start = time.time()

prediction = model.predict(np.expand_dims(poisoned_sample,axis=0))

end = time.time()

latency = end - start

print(f'Latency: {latency:.4f} seconds')

anomaly = detect_anomaly(latency)

print('Anomaly Detected:', anomaly)

route = dynamic_route(anomaly)

print('Routing Decision:', route)