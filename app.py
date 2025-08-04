from flask import Flask,render_template,request,redirect,url_for
app=Flask(__name__)

@app.route('/')
def index():
    students_list=['ali ahmed','maryan muse']
    return render_template("index.html",students=students_list)
@app.route('/about/')
def about():
    return render_template("about.html")
@app.route('/contact/')
def contact():
    return render_template("contact.html")

students_info=[]
@app.route('/add',methods=['POST','GET'])
def add_student():
    name=request.form.get('name')
    faculty=request.form.get('faculty')
    if name:
        students_info.append({'name':name,'faculty':faculty})
        return redirect(url_for('add_student'))
    return render_template("form.html",students=students_info)
    
teachers_info=[]
@app.route('/add_teacher',methods=['POST','GET'])
def add_teachers():
    name=request.form.get('name')
    faculty=request.form.get('faculty')
    phone=request.form.get('phone')
    if name:
        teachers_info.append({'name':name,'faculty':faculty,'phone':phone})
        return redirect(url_for('add_teachers'))
    return render_template("teachersform.html",teachers=teachers_info)





if __name__=="__main__":
    app.run(debug=True)