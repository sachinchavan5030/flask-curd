from flask import Flask, jsonify, request, render_template
import json

app = Flask(__name__)

def getAllTodos():
    with open("db.json", "r") as file:       # with ne file close pn houn jate  second opt file.close() call karva lagto
        # return file.read()
        return json.load(file)
        # return []
# print(getAllTodos())    
    
def addTodo(data):
    with open("db.json", "w") as file:
        # data = getAllTodos()
        # data.append(singlTodo)
        json.dump(data,file, indent=4)  # json madhe data pathavanyasathi use hoto 3 arg

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/create", methods=["POST"])
def createTodo():
    body = request.json
    data = getAllTodos()
    test = {
        "id":len(data) + 1,
        "task":body["task"]
    }
    data.append(test)
    # print(body)
    addTodo(data)
    return "todo create success"


@app.route("/read", methods=["GET"])
def readTodo():
    data = getAllTodos()
    return jsonify(data)


@app.route("/update/<int:tid>", methods=["PUT"])
def updateTodo(tid):
    data = request.json
    # print(tid)
    # print(data)
    allTodos = getAllTodos()
    todos=[]
    for item in allTodos:
        if item["id"] == tid:
            item["task"] = data["task"]
        todos.append(item)
    addTodo(todos)    
    return "todo update success"


@app.route("/delete/<int:tid>", methods=["DELETE"])
def deleteTodo(tid):
    data = getAllTodos()
    todos = []
    for item in data:
        if item["id"] != tid:
            todos.append(item)
    addTodo(todos)        
  
    return "todo delete success"




if __name__ == "__main__":
    app.run(debug=True)

