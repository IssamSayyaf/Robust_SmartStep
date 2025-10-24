import tensorflow as tf
from tensorflow.keras import Sequential
from tensorflow.keras.layers import Dense, Dropout, Flatten, Reshape

def build_dense_autoencoder(input_shape):
    model = Sequential([
        Flatten(input_shape=input_shape),
        Dense(1024, activation='relu', name='encoder_1'),
        Dropout(0.5, name='dropout_5'),
        Dense(512, activation='relu', name='latent_layer'),
        Dropout(0.5, name='dropout_2'),
        Dense(1024, activation='relu', name='decoder_1'),
        Dropout(0.3, name='dropout_22'),
        Dense(input_shape[0] * input_shape[1] * input_shape[2], activation='sigmoid', name='output_layer'),
        Reshape(input_shape)
    ])
    
    model.compile(optimizer='adam', loss='mean_squared_error')
    return model

# Define the input shape
input_shape = (6, 3, 18)

# Build the model
model = build_dense_autoencoder(input_shape)

# Calculate FLOPs
concrete_func = tf.function(lambda x: model(x))
concrete_func = concrete_func.get_concrete_function(tf.TensorSpec([1] + list(input_shape)))

# Compute FLOPs
from tensorflow.python.framework.convert_to_constants import convert_variables_to_constants_v2
from tensorflow.python.profiler import model_analyzer
from tensorflow.python.profiler.option_builder import ProfileOptionBuilder

frozen_func = convert_variables_to_constants_v2(concrete_func)
graph_info = model_analyzer.profile(frozen_func.graph,
                                    options=ProfileOptionBuilder.float_operation())

flops = graph_info.total_float_ops // 2  # divide by 2 for actual FLOPs
print(f"FLOPs: {flops}")