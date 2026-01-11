# Copyright (c) 2026, jk and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document
from frappe.utils import format_time


class SheduleShift(Document):
	def before_save(self):
		self.title= {
			format_time(self.start_time,"HH:mm") + "-" + format_time (self.end_time,"HH:mm")
		}
		

