import streamlit as st 
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split 
from sklearn.metrics import classification_report
st.title("Credit Card Fraude detection ",text_alignment='center')
oldbalanceOrg=st.number_input("Enter oldbalanceOrg")
newbalanceOrig=st.number_input("Enter newbalanceOrig")
oldbalanceDest=st.number_input("Eneter oldbalanceDest")
newbalanceDest=st.number_input("Enter newbalanceDest")
bt=st.button("Submit")
data=pd.read_csv(r"project.csv")
x=data[['oldbalanceOrg', 'newbalanceOrig','oldbalanceDest', 'newbalanceDest']]
y=data['isFraud']
x_train,x_test,y_train,y_test=train_test_split(x,y)
model=LogisticRegression()
model.fit(x_train,y_train)
result=model.predict([[oldbalanceOrg,newbalanceOrig,oldbalanceDest,newbalanceDest]])
if bt:
    if result[0]==0:
        st.write("Safe transaction")
    else:
        st.write("fraude trasaction")
    st.balloons()