from flask import Flask,render_template,request
app = Flask(__name__)
tasks=[]
completed_tasks=[]
@app.route('/',methods=['GET','POST'])
def home():
    if request.method == 'POST':
        action=request.form.get('action')
        if action == 'add':
            task=request.form.get('task_name',"").strip()
            if task:
                tasks.append(task)
        elif action == 'complete':
            print(request.form)
            index=int(request.form.get("task_index"))
            completed_tasks.append(tasks[index])
            tasks.pop(index)
        else:
            print("unexpected action")

    return render_template('index.html',tasks=tasks,completed_tasks=completed_tasks)

if __name__=='__main__':
    app.run(debug=True)