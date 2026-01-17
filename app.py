import io
import os
import numpy as np
import pandas as pd
import tensorflow as tf
from flask import Flask, render_template, request, redirect, url_for, send_from_directory
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import load_img
from tensorflow.keras.preprocessing.image import img_to_array
import rembg
import base64
import numpy as np
from PIL import Image
import PIL.Image as Image
import zipfile
import os

# Create flask instance
app = Flask(__name__)
class_labels_mc = ['Aerial Blight',
                'Bacterial_Pustule',
                'Healthy',
                'Yellow Mosaic Virus'
                ]

class_labels_bc = ['Healthy', 'Not Healthy']

class_preventive_measures = ["Your crop is healthy",  "Please consult the local agriculture officers"]


img_rows, img_cols = 224, 224
image_size = [224, 224, 3]

def unzip_model():
    zip_file_path = 'models/soyabean_multiclass_model_tflite.zip'
    destination_directory = 'models'

    if os.path.isfile(destination_directory + "/multiclass_models_tflite" + "/soyabean_multiclass_model.tflite"):
        return

    os.makedirs(destination_directory, exist_ok=True)

    try:
        with zipfile.ZipFile(zip_file_path, 'r') as zip_ref:
            zip_ref.extractall(destination_directory)
        print(f"Successfully extracted all files to '{destination_directory}'")
    except (zipfile.BadZipFile, FileNotFoundError) as e:
        print(f"Error: {e}")

def get_model(model_type):
    global interpreter
    global input_details
    global output_details

    
    # Load TFLite model globally
    if model_type == "Binary Model":
        interpreter = tf.lite.Interpreter(model_path="models/binary_model.tflite")

    else:
        interpreter = tf.lite.Interpreter(model_path="models/multiclass_models_tflite/soyabean_multiclass_model.tflite")

    interpreter.allocate_tensors()
    input_details = interpreter.get_input_details()
    output_details = interpreter.get_output_details()
    print("Model loaded!")


# Set Max size of file as 10MB.
app.config['MAX_CONTENT_LENGTH'] = 10 * 1024 * 1024

# Allow files with extension png, jpg and jpeg
ALLOWED_EXTENSIONS = ['png', 'jpg', 'jpeg']

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def check(path, model_type):
    unzip_model()
    get_model(model_type)

    # prediction
    img = load_img(path, target_size=image_size)
    x = img_to_array(img)
    x = np.expand_dims(x, axis=0).astype('float32') / 255.0

    interpreter.set_tensor(input_details[0]['index'], x)
    interpreter.invoke()

    output = interpreter.get_tensor(output_details[0]['index'])

    index = np.argmax(output)
    accuracy = int(np.array(output).max() * 100)
    return [index, accuracy]

@app.route("/")
@app.route("/home")
def home():
    return render_template('home.html')


@app.route("/predict", methods=['GET', 'POST'])
def predict():
    if request.method == 'POST':
        file = request.files['file']
        if (file):
            try:
                if file and allowed_file(file.filename):
                    model_type = request.form.get('model-type')
                    print(request.form.get('model-type'))
                    filename = file.filename
                    file_extension = filename.split('.')[-1]
                    file_path = os.path.join('static/images', "testing-image")
                    file_path_e = os.path.join('static/images', "pre-testing-image."+file_extension)
                    file.save(file_path_e)

                    # Background removal of image:
                    # Load the input image
                    input_image = Image.open(file_path_e)

                    # Convert the input image to a numpy array
                    input_array = np.array(input_image)

                    # Apply background removal using rembg
                    output_array = rembg.remove(input_array)
                    
                    # Create a PIL Image from the output array
                    output_image = Image.fromarray(output_array)

                    # Convert the image to RGB
                    output_image = output_image.convert('RGB')

                    # Save the output image
                    file_path_e = file_path + '.jpeg'
                    output_image.save(file_path_e, format='JPEG')

                    print("File saved at:", file_path_e)
                    
                    # Encoding in base 64
                    b64_encoded_image = ""
                    with open(file_path_e, "rb") as image:
                        image_bytes = image.read()
                        b64_encoded_image = base64.b64encode(image_bytes)
                        b64_encoded_image = b64_encoded_image.decode("utf-8")

                    result = check(path=file_path_e, model_type=model_type)

                    if model_type == "Binary Model":
                        # Predict the class of an image
                        if int(result[1])>= 50 :
                                disease_name = class_labels_bc[0]
                                accuracy = result[1]
                                preventive_measures = class_preventive_measures[0]
                        else:
                                disease_name = class_labels_bc[1]
                                accuracy = 100-int(result[1])
                                preventive_measures = class_preventive_measures[1]
                    
                    elif model_type == "Multiclass Model":
                            disease_name = class_labels_mc[result[0]]
                            accuracy = result[1]
                            if(result[0] == 3):
                                preventive_measures = class_preventive_measures[0]
                            else:
                                preventive_measures = class_preventive_measures[1]

                    return render_template('predict.html',
                                           disease_name=disease_name,
                                           user_image_b64=b64_encoded_image,
                                           accuracy=accuracy,
                                           preventive_measures=preventive_measures)
            except Exception as e:
                return "Error : " + str(e)

        else:
            return redirect(url_for('error', error = "Please upload the diseased file"))

        return redirect(url_for('error', error = "Please upload either a '.png', '.jpg', or '.jpeg' file."))

    elif (request.method == 'GET'):
        return redirect(url_for('predict'))

@app.route('/download-image/<path:filename>')
def download(filename):
    return send_from_directory('static', filename, as_attachment=True, mimetype='image/jpg', attachment_filename=(str(filename) + '.jpg'))

@app.route('/error')
def error():
    message = request.args.get('error')
    return render_template('error.html', error=message)

if __name__ == "__main__":
    app.run(debug=True, host=0.0.0.0)
