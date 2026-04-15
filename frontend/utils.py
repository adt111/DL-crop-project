import pickle
import numpy as np
import tensorflow as tf

# Load models
dnn_model = tf.keras.models.load_model('../models/dnn_model.h5')
lstm_model = tf.keras.models.load_model('../models/lstm_model.h5')

# Load DNN scaler & encoder
scaler = pickle.load(open('../models/scaler.pkl', 'rb'))
encoder = pickle.load(open('../models/label_encoder.pkl', 'rb'))

# Load LSTM scaler
lstm_scaler = pickle.load(open('../models/lstm_scaler.pkl', 'rb'))


# ---------------- CROP ----------------
def predict_crop(input_data):
    scaled = scaler.transform(input_data)
    pred = dnn_model.predict(scaled)
    return encoder.inverse_transform([np.argmax(pred)])[0]


# ---------------- YIELD ----------------
def predict_yield(values):
    values = list(map(float, values))

    if len(values) != 8:
        raise ValueError("Enter exactly 8 values")

    data = np.array(values).reshape(8, 1)

    # dummy area
    area = np.ones((8, 1))

    data = np.hstack((data, area))
    data = data.reshape(1, 8, 2)

    pred = lstm_model.predict(data)

    # inverse scaling using correct scaler
    pred_full = np.zeros((1, 2))
    pred_full[0][0] = pred[0][0]

    real_value = lstm_scaler.inverse_transform(pred_full)[0][0]

    return float(real_value)
