from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()


# EVENT TABLE
class Event(db.Model):
    __tablename__ = "event"

    event_id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)

    start_time = db.Column(db.DateTime, nullable=False)
    end_time = db.Column(db.DateTime, nullable=False)

    description = db.Column(db.Text)

    #This table is related to another table and db.relationship creates a connection between two models in Python.
    allocations = db.relationship('EventResourceAllocation', backref='event')#backref automatically creates a reverse relationship.


# RESOURCE TABLE
class Resource(db.Model):
    __tablename__ = "resource"

    resource_id = db.Column(db.Integer, primary_key=True)

    resource_name = db.Column(db.String(100), nullable=False)

    resource_type = db.Column(db.String(50), nullable=False)

    #This table is related to another table and db.relationship creates a connection between two models in Python.
    allocations = db.relationship('EventResourceAllocation', backref='resource')#backref automatically creates a reverse relationship.


# ALLOCATION TABLE 
class EventResourceAllocation(db.Model):
    __tablename__ = "event_resource_allocation"

    allocation_id = db.Column(db.Integer, primary_key=True)

    #Connecting the Event table id
    event_id = db.Column(
        db.Integer,
        db.ForeignKey('event.event_id'),
        nullable=False
    )

    #Connecting the Resource table id
    resource_id = db.Column(
        db.Integer,
        db.ForeignKey('resource.resource_id'),
        nullable=False
    )

def create_table():
    db.create_all()