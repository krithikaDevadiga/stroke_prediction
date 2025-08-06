from flask import Flask , render_template,request
import pickle


app=Flask(__name__)


#1. loading the model
with open("stroke-svc-model.pkl","rb")as f:
    model=pickle.load(f)

with open("smoking-lb.pkl","rb")as f:
    lb_smoking=pickle.load(f)


#2. defining the function
def predict_stroke(gender="Male",age=67.00,hypertension="No",heart_disease="Yes",avg_glucose_level=228.69,
                   bmi=36.60,smoking_status="never smoked",residence_type="Urban"):
    lst=[]#empty list for storing the values
    if gender=="Female":
        lst=lst+[0]
    elif gender=="Male":
        lst=lst+[1]
    elif gender=="Other":
        lst=lst+[2]
    lst=lst+[age]
    if hypertension=="Yes":
        lst=lst+[1]
    elif hypertension=="No":
        lst=lst+[0]
    if heart_disease=="Yes":
        lst=lst+[1]
    elif heart_disease=="No":
        lst=lst+[0]
    lst=lst+[avg_glucose_level,bmi]
   
    # or lst=lst+[bmi]
    smoking_status=list(lb_smoking.transform([smoking_status]))
    print(type(smoking_status))
    lst=lst+smoking_status
    if  residence_type=="Rural":
        lst=lst+[1,0]
    if  residence_type=="Urban":
        lst=lst+[0,1]
   
   # print(lst)
    result=model.predict([lst])
    if result==[1]:
        return "Person is having the stroke"
    elif result==[0]:
         return "Person is not having the stroke"
    print(result)




@app.route("/", methods=['GET'])
def index():
    return render_template('index.html')

@app.route('/about', methods=['GET'])
def about():
    return render_template('about.html')

# contact
@app.route('/contact', methods=['GET'])
def contact():
    return render_template('contact.html')

# methodology
@app.route('/methodology', methods=['GET'])
def methodology():
    return render_template('methodology.html')

#predict
@app.route('/predict',methods=['GET','POST'])
def predict():
    if request.method=='POST':
        gender=request.form.get('gender')
        age=float(request.form.get('age'))
        hypertension=request.form.get('hypertension')
        heart_disease=request.form.get('heart_disease')
        avg_glucose_level=float(request.form.get('avg_glucose_level'))
        bmi=float(request.form.get('bmi'))
        smoking_status=request.form.get('smoking_status')
        residence_type=request.form.get('residence_type')
        print(gender,age,hypertension,heart_disease,avg_glucose_level,bmi,smoking_status,residence_type)
        result=predict_stroke(gender=gender,age=age,hypertension=hypertension,heart_disease=heart_disease,
        avg_glucose_level=avg_glucose_level,bmi=bmi,smoking_status=smoking_status,residence_type=residence_type)
        print(result)
        return render_template('predict.html',prediction=result)
    return render_template('predict.html')

if __name__=='__main__':
    app.run(debug=True)


