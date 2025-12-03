import streamlit as st
import requests

st.set_page_config(page_title='Credit Risk Prediction',layout='centered')
st.title('Credit Risk Prediction App')
st.write('Enter the details below to predict credit risk')

with st.form(key='credit_risk_form'):
    col1,col2=st.columns(2)

    with col1:
        age=st.number_input('Age',min_value=18,max_value=100,value=30)
        sex=st.selectbox('Sex',['male','female'])
        job=st.number_input('Job (0-3)',min_value=0,max_value=3,value=1)
        housing=st.selectbox('Housing',['own','free','rent'])

    with col2:
        saving_accounts=st.selectbox('Saving accounts',['little','moderate','quite rich','rich'])
        checking_account=st.selectbox('Checking account',['little','moderate','rich'])
        credit_amount=st.number_input('Credit amount',min_value=100.0,value=1000.0)
        duration=st.number_input('Duration (in months)',min_value=1,value=12)

    submit_button=st.form_submit_button(label='Predict Credit Risk')



if submit_button:

    input_data={
        "features":{
            'Age':age,
            'Sex':sex,
            'Job':job,
            'Housing':housing,
            'Saving accounts':saving_accounts,
            'Checking account':checking_account,
            'Credit amount':credit_amount,
            'Duration':duration
        }
    }   

    try:
        response=requests.post('http://127.0.0.1:5000/predict',json=input_data) 
        if response.status_code==200:
            result=response.json()
            prediction = result.get('prediction_1', 'No prediction returned')

            if prediction==1:
                prediction='GOOD'
            elif prediction==0:
                prediction='BAD'
            else:
                prediction='No prediction returned'        
            st.success(f"The predicted credit risk is: {prediction}")
        else:
            st.error('Error in API request')
    except Exception as e:
        st.error(f"An error occurred: {e}")            



