# src/autoencoder.py

from keras.models import Sequential
from keras.layers import Flatten, Dense, Dropout, Reshape
from tensorflow.keras.optimizers import Adam
def build_dense_autoencoder(input_shape):
    model = Sequential([
        Flatten(input_shape=input_shape),
        Dense(1024, activation='relu', name='encoder_1'),
        Dropout(0.5, name='dropout_5'),
        Dense(512, activation='relu', name='latent_layer'),
        Dropout(0.5, name='dropout_2'),
        Dense(1024, activation='relu', name='decoder_1'),
        Dropout(0.3, name='dropout_22'),
        # Dense(512, activation='relu', name='encod2er_1'),
        # Dropout(0.5, name='dropo1ut_5'),
        # Dense(512, activation='relu', name='late2nt_layer'),
        # Dropout(0.5, name='drop2out_2'),
        Dense(input_shape[0] * input_shape[1] * input_shape[2], activation='sigmoid', name='output_layer'),
        Reshape(input_shape)
    ])
    #  Define the learning rate

    # Configure the Adam optimizer with the learning rate
    optimizer = Adam()

    # Compile the model with the optimizer
    model.compile(optimizer=optimizer, loss='mean_squared_error')
        
    # model.compile(optimizer='adam', loss='mean_squared_error')
    return model