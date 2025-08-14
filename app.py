from flask import Flask,render_template,redirect,request
from supabase import create_client,client
url='https://kouwrxomgtyynclyywzb.supabase.co'
key='eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImtvdXdyeG9tZ3R5eW5jbHl5d3piIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTQ5MTAyMDcsImV4cCI6MjA3MDQ4NjIwN30.fMuCN3i8264q1RyaCSHvhzVdTuc2SHjIIZmiACO6kyY'
supabase: client=create_client(url,key)
app=Flask(__name__)
@app.route('/')
def index():
    data=supabase.table('students').select('*').execute()
    students=data.data
    return render_template("index.html",students=students)
@app.route('/add_student',methods=['POST'])
def add_students():
    name=request.form['name']
    faculty=request.form['faculty']
    supabase.table('students').insert({
        'name':name,
        'faculty':faculty

    }).execute()
    return redirect('/')
@app.route('/delete_student/<int:id>') 
def delete_student(id): 
    supabase.table('students').delete().eq('id', id).execute() 
    return redirect('/') 

if __name__=="__main__":
    app.run(debug=True)

