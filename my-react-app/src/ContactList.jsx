import React from "react"

const ContactList = ({contacts, onDelete, onUpdate}) => {
    return <div>
        <h2>Contacts</h2>
        <table border={"1"} cellPadding={"8"}>
            <thead>
                <tr>
                    <th>First Name</th>
                    <th>Last Name</th>
                    <th>Email</th>
                    <th>Actions</th>
                </tr>
            </thead>
            <tbody>
                {contacts.map((contact) => (
                    <tr key={contact.id}>
                        <td>{contact.first_name}</td>
                        <td>{contact.last_name}</td>
                        <td>{contact.email}</td>
                        <td>
                            <button onClick={() => onUpdate(contact)}>update</button>
                            <button onClick={() => onDelete(contact)}>delete</button>
                        </td>
                    </tr>
                ))}
            </tbody>
        </table>
    </div>
}

export default ContactList