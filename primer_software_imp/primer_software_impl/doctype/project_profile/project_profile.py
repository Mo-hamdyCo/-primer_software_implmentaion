# Copyright (c) 2025, M.hmady and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class ProjectProfile(Document):
	def validate(self):
		self.update_meet_counts()

	def update_meet_counts(self):
		# result = frappe.db.sql("""
		#     SELECT type_of_meet, COUNT(*) as total
		#     FROM `tabAgenda - MeetsMang`
		#     WHERE project_imple = %s
		#     AND meet_status = 'Done'
		#     GROUP BY type_of_meet
		# """, (self.name,), as_dict=True)
		
		self.offline_meets = frappe.db.count("Agenda - MeetsMang",{"project_imple":self.name , 'meet_status':"Done" , "type_of_meet":"Offline"})
		self.online_meets = frappe.db.count("Agenda - MeetsMang",{"project_imple":self.name , 'meet_status':"Done" , "type_of_meet":"Online"})

