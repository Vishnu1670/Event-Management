from flask import Blueprint, request, render_template, jsonify#Used for API response
from models import db, Event, Resource, EventResourceAllocation
from datetime import datetime

api = Blueprint('api', __name__)

#The api that used for returning the home page(index.html)
@api.route('/home')
def home():
    return render_template('index.html')

#used to view the event table
@api.route('/home/view_event')
def view_event():
    events = Event.query.all()
    return render_template('view_event.html',events=events)

@api.route('/home/add_event', methods=['GET','POST'])
def add_event():

    if request.method == 'POST':

        title = request.form['title']
        start_time_str = request.form['start_time']
        end_time_str = request.form['end_time']
        description = request.form['description']

        if not title or not start_time_str or not end_time_str or not description:
            return jsonify({"message": "All Details required"})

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
        if conflict_event:
            return jsonify({"message": "Conflict with event Time...Alredy a event is booked!"})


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
    

@api.route('/home/delete_event/<int:event_id>', methods=['DELETE'])
def delete_event(event_id):

    event = Event.query.get(event_id)

    if not event:
        return jsonify({"message": "Event not found"}), 404
    try:
        db.session.delete(event)
        db.session.commit()
        return jsonify({"message": "Event deleted successfully"})
    except Exception as e:#e means actual erro name
        db.session.rollback()#Undo all database changes made in the current transaction
        print(f"Delete Error: {e}")
        return jsonify({"message": "Database error occurred"}), 500

@api.route('/home/edit_event/<int:event_id>')
def edit_event(event_id):

    event = Event.query.get(event_id)

    if not event:
        return "Event not found"

    return render_template("edit_event.html", event=event)


@api.route('/home/update_event/<int:event_id>', methods=['POST'])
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
        #check the event id 
        Event.event_id != event_id ,
        Event.start_time < end_time,
        Event.end_time > start_time
        ).limit(1).first()

    if conflict_event:
        return jsonify({"message": "Conflict with event Time...Alredy a event is booked!"})

    event.title = data["title"]
    event.start_time = start_time
    event.end_time = end_time
    event.description = data["description"]

    db.session.commit()

    return jsonify({"message": "Event updated successfully"})

#----------------------------------------------------------------------------------------------------------------------------------------------

#view Resourse
@api.route('/home/view_resource')
def view_resource():

    resources = Resource.query.all()

    return render_template(
        "view_resource.html",
        resources=resources
    )


# ADD RESOURCE
@api.route('/home/add_resource', methods=['POST'])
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
@api.route('/home/delete_resource/<int:resource_id>', methods=['DELETE'])
def delete_resource(resource_id):
    resource = Resource.query.get(resource_id)

    if not resource:
        return jsonify({"message": "Resource not found"}), 404

    try:
        db.session.delete(resource)
        db.session.commit()
        return jsonify({"message": "Resource deleted successfully"})
    except Exception as e:#e means actual erro name
        db.session.rollback()#Undo all database changes made in the current transaction
        print(f"Delete Error: {e}")
        return jsonify({"message": "Database error occurred"}), 500


#view edit Resource
@api.route('/home/edit_resource/<int:resource_id>')
def edit_resource_page(resource_id):
    resource = Resource.query.get(resource_id)
    return render_template("edit_resources.html", resource=resource)


#Edit resource
@api.route('/home/update_resource/<int:resource_id>', methods=['POST'])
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

#------------------------------------------------------------------------------------------------------------------------------------------------
# ADD ALLOCATION
@api.route('/home/add_allocation', methods=['POST'])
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

    # SELECT *FROM event_resource_allocation
    # WHERE event_id = ? AND resource_id = ?
    # LIMIT 1;

    if conflict:
        return jsonify({"message": "Resource already allocated to this event"})

    allocation = EventResourceAllocation(
        event_id=event_id,
        resource_id=resource_id
    )

    db.session.add(allocation)
    db.session.commit()

    return jsonify({"message": "Allocation added successfully"})


@api.route('/home/view_allocation')
def view_allocation():

    allocations = EventResourceAllocation.query.all()

    return render_template(
        "view_allocate.html",
        allocations=allocations
    )


# DELETE ALLOCATION
@api.route('/home/delete_allocation/<int:allocation_id>', methods=['DELETE'])
def delete_allocation(allocation_id):

    allocation = EventResourceAllocation.query.get(allocation_id)

    if not allocation:
        return jsonify({"message": "Allocation not found"})

    try:
        db.session.delete(allocation)
        db.session.commit()
        return jsonify({"message": "Allocation deleted successfully"})
    except Exception as e:#e means actual erro name
        db.session.rollback()#Undo all database changes made in the current transaction
        print(f"Delete Error: {e}")
        return jsonify({"message": "Database error occurred"}), 500