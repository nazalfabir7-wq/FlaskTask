from flask import Flask, render_template, request
app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/result', methods=['POST'])
def result():
    name = request.form['name']
    maths = int(request.form['maths'])
    science = int(request.form['science'])
    english = int(request.form['english'])
    total = maths+science+english
    average = total/3
    
    def grade(avg):
        if avg>=90:
            return "A+"
        elif avg>=80:
            return "A"
        elif avg>=70:
            return "B+"
        elif avg>=60:
            return "B"
        elif avg>=50:
            return "C+"
        elif avg>=40:
            return "C"
        else:
            return "Failed"
        
    Grade = grade(average)

    def remark(avg):
        if avg>=90:
            return "Outstanding"
        elif avg>=80:
            return "Excellent"
        elif avg>=70:
            return "Good"
        elif avg>=60:
            return "Average"
        else:
            return "Needs to improve"
        
    Remark = remark(average)

    return render_template(
        'result.html',
        name = name,
        maths = maths,
        science = science,
        english = english,
        total=total,
        average=average,
        Grade=Grade,
        Remark=Remark
    )

if __name__ == '__main__':
    app.run(debug=True)
     