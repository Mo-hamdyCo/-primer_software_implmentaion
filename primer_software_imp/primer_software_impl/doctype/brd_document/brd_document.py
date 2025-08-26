# Copyright (c) 2025, M.hmady and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class BRDDocument(Document):
    def on_submit(self):
        print("Get Run")
        ProjProf = frappe.get_doc("Project Profile", self.project_impl)

        # امسح الجدول القديم (لو عايز تزامن كامل مش مجرد إضافة)
        ProjProf.set("brd", [])

        # ضيف من جديد
        for row in self.brd_table:
            ProjProf.append("brd", {
                "requirement_title": row.requirement_title,
                "business_area": row.business_area,
                "business_rec_status": row.business_rec_status,
                "objective": row.objective,
                "priority": row.priority,
            })

        for row in self.stakeholder:
            ProjProf.append("stackholder_reg",{
                "stakeholder_name": row.stakeholder_name,
                "role": row.role,
                "email": row.email,
                "phone": row.phone,
                "title_of_deparment": row.title_of_deparment,
            })

        for row in self.table_eyeb:
            ProjProf.append("project_milestone",{
                "milestone_name": row.milestone_name,
                "status": row.status,
                "start_date": row.start_date,
                "end_date": row.end_date,
                "description": row.description
            })

        ProjProf.save(ignore_permissions=True)
        frappe.db.commit()

