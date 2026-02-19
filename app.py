from flask import Flask, render_template,request,redirect,url_for
from flask_mysqldb import MySQL

app = Flask(__name__)

app.config["MYSQL_USER"] = "root"
app.config["MYSQL_PASSWORD"] = "Pallavi28@"
app.config["MYSQL_HOST"] = "localhost"
app.config["MYSQL_PORT"] = 3306
app.config["MYSQL_DB"] = "employeedb"

mysql = MySQL(app)

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/reg")
def addEmp():
    return render_template("add.html")


@app.route("/saveReg",methods=['GET','POST'])
def regSaveData():
    if request.method == "POST":
        eid= request.form['eid']
        efname= request.form['efname']
        elname= request.form['elname']
        egender= request.form['egender']
        edob= request.form['edob']
        eno= request.form['eno']
        eemail= request.form['eemail']
        eaddr= request.form['eaddr']
        ecity= request.form['ecity']
        estate= request.form['estate']
        edepart= request.form['edepart']
        edesign= request.form['edesign']
        ejoin= request.form['ejoin']
        esal= request.form['esal']
        ebank= request.form['ebank']
        eaccount= request.form['eaccount']
        erole= request.form['erole']
        eusername= request.form['eusername']
        epass= request.form['epass']

        cursor = mysql.connection.cursor()
        sql = "insert into emptable (eid,efname,elname,egender,edob,eno,eemail,eaddr,ecity,estate,edepart,edesign,ejoin,esal,ebank,eaccount,erole,eusername,epass) values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"
        cursor.execute(sql,(eid,efname,elname,egender,edob,eno,eemail,eaddr,ecity,estate,edepart,edesign,ejoin,esal,ebank,eaccount,erole,eusername,epass))
        mysql.connection.commit()

    return render_template("index.html",msg="Registration successfully Done!")    
        
@app.route("/show")
def showPage():
    cursor= mysql.connection.cursor()
    cursor.execute("select * from emptable")
    employee = cursor.fetchall()
    mysql.connection.commit()
    return render_template("view.html",employee= employee)


@app.route("/delete/<int:eid>")
def DeleteEmp(eid):
    cursor = mysql.connection.cursor()
    sql= "delete from emptable where eid=%s"
    cursor.execute(sql,(eid,))
    mysql.connection.commit()

    return redirect(url_for("showPage"))

@app.route("/edit/<int:eid>")
def editPage(eid):
    cursor=mysql.connection.cursor()
    sql="select * from emptable where eid=%s"
    cursor.execute(sql,(eid,))
    employee= cursor.fetchone()
    mysql.connection.commit()

    return render_template("edit.html",employee=employee)

@app.route("/update",methods=['GET','POST'])
def updateData():
    if request.method == "POST":

        eid= request.form['eid']
        efname= request.form['efname']
        elname= request.form['elname']
        egender= request.form['egender']
        edob= request.form['edob']
        eno= request.form['eno']
        eemail= request.form['eemail']
        eaddr= request.form['eaddr']
        ecity= request.form['ecity']
        estate= request.form['estate']
        edepart= request.form['edepart']
        edesign= request.form['edesign']
        ejoin= request.form['ejoin']
        esal= request.form['esal']
        ebank= request.form['ebank']
        eaccount= request.form['eaccount']
        erole= request.form['erole']
        eusername= request.form['eusername']
        epass= request.form['epass']

        cursor=mysql.connection.cursor()
        sql ="update emptable set efname=%s,elname=%s,egender=%s,edob=%s,eno=%s,eemail=%s,eaddr=%s,ecity=%s,estate=%s,edepart=%s,edesign=%s,ejoin=%s,esal=%s,ebank=%s,eaccount=%s,erole=%s,eusername=%s,epass=%s where eid=%s"
        cursor.execute(sql,(efname,elname,egender,edob,eno,eemail,eaddr,ecity,estate,edepart,edesign,ejoin,esal,ebank,eaccount,erole,eusername,epass,eid))
        mysql.connection.commit()

    return redirect(url_for("showPage"))





if __name__ == "__main__":
    app.run(debug = True)