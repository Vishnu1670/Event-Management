from flask import Flask,request,render_template,redirect,jsonify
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

@app.route('/home')
def home():
    return render_template('index.html')

@app.route('/home/view_event')
def view_event():
    events = Event.query.all()
    return render_template('view_event.html',events=events)

@app.route('/home/add_event', methods=['GET','POST'])
def add_event():

    if request.method == 'POST':

        title = request.form['title']
        start_time_str = request.form['start_time']
        end_time_str = request.form['end_time']
        description = request.form['description']

        if not start_time_str or not end_time_str:
            return jsonify({"message": "Start and End time required"})

        start_time = datetime.strptime(start_time_str, "%Y-%m-%dT%H:%M")
        end_time = datetime.strptime(end_time_str, "%Y-%m-%dT%H:%M")

        #check the start time and end time
        if start_time >= end_time:
            return jsonify({"message": "Conflict: Start time must be before End time"})

        # #get the all data in event
        # events = Event.query.all()

        # # Check conflict using Python loop
        # for event in events:
        #     if event.start_time < end_time and event.end_time > start_time:
        #         return jsonify({
        #             "message": f"Conflict with event '{event.title}'"
        #         })
        conflict_event = Event.query.filter(
            Event.start_time < end_time,
            Event.end_time > start_time
        ).limit(1).first()
        #SELECT *
        #FROM event
        #WHERE start_time < 'new_end_time'
        #AND end_time > 'new_start_time'
        #LIMIT 1;

        new_event = Event(
            title=title,
            start_time=start_time,
            end_time=end_time,
            description=description
        )

        db.session.add(new_event)
        db.session.commit()

        return jsonify({"message": "Event added successfully"})

    return render_template("index.html")
    

@app.route('/home/delete_event/<int:event_id>', methods=['POST'])
def delete_event(event_id):

    event = Event.query.get(event_id)

    if not event:
        return jsonify({"message": "Event not found"}), 404

    db.session.delete(event)
    db.session.commit()

    return jsonify({"message": "Event deleted successfully"})

@app.route('/home/edit_event/<int:event_id>')
def edit_event(event_id):

    event = Event.query.get(event_id)

    if not event:
        return "Event not found"

    return render_template("edit_event.html", event=event)


@app.route('/home/update_event/<int:event_id>', methods=['POST'])
def update_event(event_id):

    event = Event.query.get(event_id)

    if not event:
        return jsonify({"message": "Event not found"}), 404

    data = request.json

    start_time = datetime.strptime(data["start_time"], "%Y-%m-%dT%H:%M")
    end_time = datetime.strptime(data["end_time"], "%Y-%m-%dT%H:%M")

    # Edge case
    if start_time >= end_time:
        return jsonify({"message": "Conflict: Start time must be before End time"})

    # Conflict check excluding current event
    conflict_event = Event.query.filter(
        Event.event_id != event_id,
        Event.start_time < end_time,
        Event.end_time > start_time
    ).first()

    if conflict_event:
        return jsonify({
            "message": f"Conflict with event '{conflict_event.title}'"
        })

    event.title = data["title"]
    event.start_time = start_time
    event.end_time = end_time
    event.description = data["description"]

    db.session.commit()

    return jsonify({"message": "Event updated successfully"})

#view Resourse
@app.route('/home/view_resource')
def view_resource():

    resources = Resource.query.all()

    return render_template(
        "view_resource.html",
        resources=resources
    )


# ADD RESOURCE
@app.route('/home/add_resource', methods=['POST'])
def add_resource():

    resource_name = request.form.get('resource_name')
    resource_type = request.form.get('resource_type')

    if not resource_name or not resource_type:
        return jsonify({"message": "All fields are required"}), 400

    new_resource = Resource(
        resource_name=resource_name,
        resource_type=resource_type
    )

    db.session.add(new_resource)
    db.session.commit()
    return jsonify({"message": "Resource added successfully"})

        
# DELETE RESOURCE
@app.route('/home/delete_resource/<int:resource_id>', methods=['POST'])
def delete_resource(resource_id):
    # Use resource_id because that is the name in your Model
    resource = Resource.query.get(resource_id)

    if not resource:
        return jsonify({"message": "Resource not found"}), 404

    try:
        db.session.delete(resource)
        db.session.commit()
        return jsonify({"message": "Resource deleted successfully"})
    except Exception as e:
        db.session.rollback()
        print(f"Delete Error: {e}")
        return jsonify({"message": "Database error occurred"}), 500



#view edit Resource
@app.route('/home/edit_resource/<int:resource_id>')
def edit_resource_page(resource_id):
    resource = Resource.query.get_or_404(resource_id)
    return render_template("edit.resources.html", resource=resource)


#Edit resource
@app.route('/home/update_resource/<int:resource_id>', methods=['POST'])
def update_resource(resource_id):
    resource = Resource.query.get(resource_id)

    if not resource:
        return jsonify({"message": "Resource not found"}), 404

    resource_name = request.form.get('resource_name')
    resource_type = request.form.get('resource_type')

    if not resource_name or not resource_type:
        return jsonify({"message": "All fields required"}), 400

    resource.resource_name = resource_name
    resource.resource_type = resource_type

    db.session.commit()

    return jsonify({"message": "Resource updated successfully"})



# ADD ALLOCATION
@app.route('/home/add_allocation', methods=['POST'])
def add_allocation():

    event_id = request.form.get("event_id")
    resource_id = request.form.get("resource_id")

    if not event_id or not resource_id:
        return jsonify({"message": "Event and Resource required"}), 400

    # check event
    event = Event.query.get(event_id)
    if not event:
        return jsonify({"message": "Event not found"}), 404

    # check resource
    resource = Resource.query.get(resource_id)
    if not resource:
        return jsonify({"message": "Resource not found"}), 404

    # prevent duplicate allocation
    conflict = EventResourceAllocation.query.filter_by(
        event_id=event_id,
        resource_id=resource_id
    ).first()

    if conflict:
        return jsonify({"message": "Resource already allocated to this event"})

    allocation = EventResourceAllocation(
        event_id=event_id,
        resource_id=resource_id
    )

    db.session.add(allocation)
    db.session.commit()

    return jsonify({"message": "Allocation added successfully"})


@app.route('/home/view_allocation')
def view_allocation():

    allocations = EventResourceAllocation.query.all()

    return render_template(
        "view_allocate.html",
        allocations=allocations
    )


# DELETE ALLOCATION
@app.route('/home/delete_allocation/<int:allocation_id>', methods=['POST'])
def delete_allocation(allocation_id):

    allocation = EventResourceAllocation.query.get(allocation_id)

    if not allocation:
        return jsonify({"message": "Allocation not found"})

    db.session.delete(allocation)
    db.session.commit()

    return jsonify({"message": "Allocation deleted successfully"})

if __name__ == "__main__":
    app.run(debug=True)


