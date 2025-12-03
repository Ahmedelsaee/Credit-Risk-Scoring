import joblib
import pandas as pd
from flask import Flask,request,jsonify

app=Flask(__name__)

with open('xgboost_credit_risk_model.pkl','rb') as f:
    model=joblib.load(f)

with open('encoding housing column.pkl','rb') as f:
    encoder=joblib.load(f)


def preprocessing_input(data):
    data['Sex']=data['Sex'].map({'female':0,'male':1})
    data['Saving accounts']=data['Saving accounts'].map({'little':0,'moderate':1,'quite rich':2,'rich':3})
    data['Checking account']=data['Checking account'].map({'little':0,'moderate':1,'rich':2})
    data['Housing']=encoder.transform(data['Housing'])

    return data

def make_prediction(data):
    prediction=model.predict(data)
    return prediction


@app.route("/predict", methods=['GET','POST'])
def predict():
    if request.method=='GET':
        return jsonify({'response':'Please use POST method to get predictions'})
    data=request.get_json()
    features=data['features']
    data=pd.DataFrame([features])

    data=preprocessing_input(data)
    pred=make_prediction(data)

    out={}
    cnt=1
    for p in pred:
        out[f"prediction_{cnt}"]=int(p)
        cnt+=1

    return jsonify(out)


@app.route("/credit_risk",methods=['GET','POST']) 
def home():
    return jsonify({"response":"Welcome to the Credit Risk Prediction API"})

if __name__=='__main__':
    app.run(host='0.0.0.0',port=5000,debug=True)       





#['Age', 'Sex', 'Job', 'Housing', 'Saving accounts','Checking account', 'Credit amount', 'Duration']    