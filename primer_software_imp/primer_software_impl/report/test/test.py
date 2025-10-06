# Copyright (c) 2025, M.hmady and contributors
# For license information, please see license.txt

import frappe

def get_columns():
	return [
		{"label": "Employee", "fieldname": "employee", "fieldtype": "Link", "options": "Employee", "width": 120},
		{"label": "Employee Name", "fieldname": "employee_name", "fieldtype": "Data", "width": 150},
		{"label": "User ID", "fieldname": "user_id", "fieldtype": "Link", "options": "User", "width": 120},
		{"label": "Company", "fieldname": "company", "fieldtype": "Link", "options": "Company", "width": 120},
		{"label": "Energy Points", "fieldname": "energy_points", "fieldtype": "Float", "width": 120},
		{"label": "Target Weight", "fieldname": "target_weight", "fieldtype": "Float", "width": 120},
		{"label": "KPI Bonus", "fieldname": "kpi_target", "fieldtype": "Currency", "width": 120},
		{"label": "Achievement %", "fieldname": "achievement", "fieldtype": "Percent", "width": 130},
		{"label": "KPI Bonus Actual", "fieldname": "kpi_bonus", "fieldtype": "Currency", "width": 120}
	]

def get_data(filters=None):
	if filters is None:
		filters = {}

	from_date = filters.get("from_date")
	to_date = filters.get("to_date")
	company = filters.get("company")

	employee_filters = {"status": "Active"}
	if company:
		employee_filters["company"] = company

	employees = frappe.get_list(
		"Employee",
		filters=employee_filters,
		fields=["name as employee", "employee_name", "user_id", "company"]
	)

	for emp in employees:
		conditions = "user = %s"
		params = [emp["user_id"]]

		if from_date:
			conditions += " AND creation >= %s"
			params.append(from_date)
		if to_date:
			conditions += " AND creation <= %s"
			params.append(to_date)

		emp["energy_points"] = frappe.db.sql(f"""
			SELECT SUM(points)
			FROM `tabEnergy Point Log`
			WHERE {conditions}
		""", params)[0][0] or 0

		kpi_row = frappe.db.get_all(
			"Employee KPI Target",
			filters={"parent": emp["employee"]},
			fields=["kpi_target_weight", "kpi_target_amount"],
			limit=1
		)

		if kpi_row:
			emp["target_weight"] = kpi_row[0]["kpi_target_weight"]
			emp["kpi_target"] = kpi_row[0]["kpi_target_amount"]
		else:
			emp["target_weight"] = 0
			emp["kpi_target"] = 0

		if emp["target_weight"] > 0:
			emp["achievement"] = round((emp["energy_points"] / emp["target_weight"]) * 100, 2)
		else:
			emp["achievement"] = 0

		emp["kpi_bonus"] = round((emp["achievement"] / 100) * emp["kpi_target"], 2)

	return employees

# 👇 لازم الدالة دي تبقى موجودة
def execute(filters=None):
	columns = get_columns()
	data = get_data(filters)
	return columns, data
