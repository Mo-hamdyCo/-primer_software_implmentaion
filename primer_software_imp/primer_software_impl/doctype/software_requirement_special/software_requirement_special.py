# Copyright (c) 2025, M.hmady and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class SoftwareRequirementspecial(Document):
    def on_submit(self):
        print("get Run")

        # جلب Project Profile بناءً على الرابط
        ProjProf = frappe.get_doc("Project Profile", self.project_profile)

        # تفريغ الجدول القديم
        ProjProf.set("srs", [])

        # إضافة السطور من الجدول الحالي
        for row in self.srs_table:
            ProjProf.append("srs", {
                "feature_name": row.feature_name,
                "complexity": row.complexity,
                "feature_on": row.feature_on,
                "system_inputs": row.system_inputs,
                "system_outputs": row.system_outputs,
                "doctypes": row.doctypes,
                "info_newdoctype": row.info_newdoctype,
            })

        # حفظ التغييرات
        ProjProf.save(ignore_permissions=True)
        frappe.db.commit()
