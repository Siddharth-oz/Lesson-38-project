from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def calculate_bmi():
    bmi = None
    category = ""
    weight = ""
    height = ""

    if request.method == 'POST':
        try:
            weight = float(request.form['weight'])
            height = float(request.form['height'])
            height_in_meters = height / 100
            
            bmi_value = weight / (height_in_meters ** 2)
            bmi = round(bmi_value, 2)
            
            if bmi < 18.5:
                category = "Underweight"
            elif 18.5 <= bmi < 24.9:
                category = "Normal weight"
            elif 25 <= bmi < 29.9:
                category = "Overweight"
            else:
                category = "Obesity"
                
        except ValueError:
            category = "Invalid input. Please enter numeric values."

    return render_template('index.html', bmi=bmi, category=category, weight=weight, height=height)

if __name__ == '__main__':
    app.run(debug=True, port=5000)