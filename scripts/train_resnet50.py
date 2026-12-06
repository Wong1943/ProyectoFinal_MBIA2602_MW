# Mejora opcional: requiere requirements-resnet.txt y mayor capacidad de computo.
from pathlib import Path
import tensorflow as tf
ROOT=Path(__file__).resolve().parents[1]
train=tf.keras.utils.image_dataset_from_directory(ROOT/'data/vision/train',image_size=(224,224),batch_size=16,validation_split=.2,subset='training',seed=42)
val=tf.keras.utils.image_dataset_from_directory(ROOT/'data/vision/train',image_size=(224,224),batch_size=16,validation_split=.2,subset='validation',seed=42)
base=tf.keras.applications.ResNet50(weights='imagenet',include_top=False,input_shape=(224,224,3)); base.trainable=False
model=tf.keras.Sequential([tf.keras.layers.Rescaling(1./255),tf.keras.layers.RandomFlip('horizontal'),base,tf.keras.layers.GlobalAveragePooling2D(),tf.keras.layers.Dropout(.3),tf.keras.layers.Dense(3,activation='softmax')])
model.compile(optimizer='adam',loss='sparse_categorical_crossentropy',metrics=['accuracy']); model.fit(train,validation_data=val,epochs=5); model.save(ROOT/'app/models/resnet50_gatos.keras')
