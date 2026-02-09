from flask import Flask,jsonify,request
from random import randint
from collections import defaultdict


d={
    "correct":0,
    "incorrect":0,
    "attempt":0,
    "question":"",
    "question_count":0
}

q={
    "question":"",
    "answer":0
}

ops="+-"

@app.route("/get_question")
def  generate_question():
    first=randint(0,100)
    second=randint(0,100)
    op=ops[randint(0,1)]
    d["question"]=f"{first} {op} {second}"
    d["question_count"]+=1
    return jsonify("question":d["question"])

@app.route("/check_result")
def check_result():
    
