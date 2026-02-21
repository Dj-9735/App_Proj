from flask import request, jsonify
from config import app, db
from models import Contacts

@app.route("/contacts", methods = ["GET"]) #This is a Declerator which will route us to contacts and get the data in it.
def get_contacts(): #function that gets the data
    contacts = Contacts.query.all() #gets all python data in contacts
    json_entry = list(map(lambda x: x.to_json(), contacts)) #gets all the json data and put it in a list
    return jsonify({"contacts": json_entry}) 

@app.route("/create_contact", methods = ["POST"])
def create_contact(): #check whether details exist or are there any blank sections left
    first_name = request.json.get("first_name")
    last_name = request.json.get("last_name")
    email = request.json.get("email")
    
    if not first_name or not last_name or not email:
        return(jsonify({"message: Please Enter Student Details"}),
            400   )
    
    new_contact = Contacts(first_name=first_name,last_name=last_name,email=email)
    try:
        db.session.add(new_contact) #add the contact details to the database
        db.session.commit() #commit to Database
    except Exception as e:
        return jsonify({"message": str(e)}), 400
    return jsonify({"message: Student Details Submitted!"}), 201

@app.route("/update_contact/<int:user_id>", methods = ["PATCH"])
def update_contact(user_id):
    contact = Contacts.query.get(user_id)
    
    if not contact:
        return jsonify({"message": "Contact Not Found"}), 404
    
    data = request.json
    contact.first_name = data.get("first_name", contact.first_name) #gets the data from client and puts into database that is student details
    contact.last_name = data.get("last_name", contact.last_name)
    contact.email = data.get("email", contact.email)
    
    db.session.commit()
    
    return jsonify({"message": "Student Details Updated!"}), 200

@app.route("/Delete_Details/<int:user_id>", methods = ["DELETE"])
def delete_details(user_id):
    contact = Contacts.query.get(user_id)
    
    if not contact:
        return jsonify({"message": "Student Not Found"}), 404
    
    db.session.delete(contact)
    db.session.commit()
    
    return jsonify({"message": "Student Details Deleted!"}), 200

if __name__ =="__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)