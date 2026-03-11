from flask import Flask,request,render_template,redirect,jsonify,url_for
from models import db,Event,Resource,EventResourceAllocation
from flask_migrate import Migrate
from datetime import datetime

app = Flask(__name__) 


#To connect the python and Mysql
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:1122@localhost/event_management'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

#To connect database object to the flask app
db.init_app(app) 
migrate = Migrate(app,db)#To reflect the table package everytime to the sql we use migrate

@app.route('/')
def home():
    events = Event.query.all()
    return render_template("index.html", events=events)


@app.route('/event/add',methods=['POST'])
def add_event():
    #To store the values in the event table
    title = request.form.get("title")
    start_time = request.form.get("start_time")
    end_time = request.form.get("end_time")
    description = request.form.get("description")

    # time format
    start_time = datetime.fromisoformat(start_time)
    end_time = datetime.fromisoformat(end_time)

    #TO show error if the end time is grater than start time 
    if start_time >= end_time:
        return "End time must be greater than start time"

    event = Event(title=title,start_time=start_time,end_time=end_time,description=description)
    db.session.add(event)
    db.session.commit()
    return redirect(url_for("home"))


@app.route('/event/delete/<int:event_id>',methods= ['DELETE'])
def delete_event(event_id):
    event = Event.query.get(event_id)
    if not event:
        return jsonify({"error": "Event not found"}), 404

    db.session.delete(event)
    db.session.commit()

    return jsonify({"message": "Event deleted successfully"}), 200

@app.route('/event')
def view_events():
    events = Event.query.all()
    return render_template("event.html", events=events)

# @app.route('event/edit/<int:event_id>', methods=['GET', 'POST'])
# def edit_event(event_id):

#     event = Event.query.get(event_id)

#     if request.method == "POST":
#         new_name = request.form.get("item_input")










if __name__ == "__main__":
    app.run(debug=True)