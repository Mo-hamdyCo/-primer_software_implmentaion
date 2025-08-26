# Copyright (c) 2025, M.hmady and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class UATDocument(Document):
	def on_submit(self):
		print("Get Runer")

		ProjProf = frappe.get_doc("Project Profile",self.project_impl)

		ProjProf.set("uat",[])

		for	row in	self.uat_details:
			print(row.test_by,row.status,row.test_date,row.uat_to_date,row.user_story,row.comment_of_modif,row.actual_result,row.comment)
			ProjProf.append("uat", {
				"test_by":row.test_by,
				"status": row.status,
				"test_date": row.test_date,
				"uat_to_date": row.uat_to_date,
				"user_story": row.user_story,
				"comment_of_modif": row.comment_of_modif,
				"actual_result": row.actual_result,
				"comment": row.comment,
			})
		
		ProjProf.save(ignore_permissions=True)
		frappe.db.commit()