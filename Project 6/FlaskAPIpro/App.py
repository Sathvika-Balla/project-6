from flask import Flask, request, jsonify
import os


app = Flask(__name__)
Upload_folder = 'Uploads'
os.mkdir(Upload_folder, exist_ok=True)
DB_name="Supply.db"



@app.route("")
def home():
    return jsonify({'message':'Flask Api with React Js Project'})




@app.route("/upload", methods=['POST'])
def upload():
    if 'file' not in request.files:
        return jsonify({'error':'CSV File is not Found'})
        
    return jsonify({'message':'Flask Api with React Js Project'})

if __name__ == "__main__":
    app.run(host="0.0.0.0",port=5000, debug=True)
    
