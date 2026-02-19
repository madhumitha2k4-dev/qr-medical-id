from flask import Flask, render_template, request, redirect, url_for
import qrcode
import os

app = Flask(__name__)

# Folder to save QR codes and user data
QR_FOLDER = os.path.join('static', 'qrcodes')
USER_FOLDER = os.path.join('users')
os.makedirs(QR_FOLDER, exist_ok=True)
os.makedirs(USER_FOLDER, exist_ok=True)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    # Collect form data
    name = request.form['name']
    age = request.form['age']
    gender = request.form['gender']
    blood = request.form['blood']
    allergies = request.form['allergies']
    diseases = request.form['diseases']
    medications = request.form['medications']
    surgeries = request.form['surgeries']
    emergency_name = request.form['emergency_name']
    emergency_phone = request.form['emergency_phone']
    donor = request.form['donor']
    doctor_name = request.form['doctor_name']
    doctor_phone = request.form['doctor_phone']

    # Create a safe filename
    safe_name = name.replace(" ", "_").lower()

    # Save user data in a .txt file
    with open(os.path.join(USER_FOLDER, f'{safe_name}.txt'), 'w') as f:
        f.write(f"{name}\n{age}\n{gender}\n{blood}\n{allergies}\n{diseases}\n")
        f.write(f"{medications}\n{surgeries}\n{emergency_name}\n{emergency_phone}\n")
        f.write(f"{donor}\n{doctor_name}\n{doctor_phone}")

    # Create a profile link
    profile_url = request.url_root + 'profile/' + safe_name

    # Generate QR code with that link
    img = qrcode.make(profile_url)
    qr_path = os.path.join(QR_FOLDER, f"{safe_name}.png")
    img.save(qr_path)

    # Return result page with QR and link
    return render_template('result.html',
                           qr_image=f'/static/qrcodes/{safe_name}.png',
                           profile_link=profile_url)

@app.route('/profile/<username>')
def profile(username):
    filepath = os.path.join(USER_FOLDER, f'{username}.txt')

    if not os.path.exists(filepath):
        return "Profile not found", 404

    # Read stored data
    with open(filepath, 'r') as f:
        lines = f.read().splitlines()

    # Unpack the details
    (name, age, gender, blood, allergies, diseases, medications, surgeries,
     emergency_name, emergency_phone, donor, doctor_name, doctor_phone) = lines

    return render_template('profile.html',
                           name=name,
                           age=age,
                           gender=gender,
                           blood=blood,
                           allergies=allergies,
                           diseases=diseases,
                           medications=medications,
                           surgeries=surgeries,
                           emergency_name=emergency_name,
                           emergency_phone=emergency_phone,
                           donor=donor,
                           doctor_name=doctor_name,
                           doctor_phone=doctor_phone)

if __name__ == '__main__':
    app.run(host='0.0.0.0',
            port=5000, debug=True)