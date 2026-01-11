# Copyright (c) 2026, jk and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Appointments(Document):
    pass
    
	# def after_insert(self):
	# 	print("your queue is:",self.add_to_appointment_queue())

	# def add_to_appointment_queue(self):
	# 	q = frappe.get_doc({
	# 		"doctype":"Appointment Queue",
			
	# 			"date": self.date,
	# 			"shift": self.shift,
	# 			"clinic": self.clinic,

	# 		},
	# 	)

		
	# 	q.append("queue",{"appointments":self.name,"status":"pending"})
	# 	q.save(ignore_permissions=True)

	# 	return len(q.queue)

    
	 
	

