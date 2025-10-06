// Copyright (c) 2025, M.hmady and contributors
// For license information, please see license.txt

frappe.query_reports["Test"] = {
	"filters": [
		{
			fieldname: "from_date",
			label: __("From Date"),
			fieldtype: "Date",
			default: erpnext.utils.get_fiscal_year(frappe.datetime.get_today(), true)[1],
		},
		{
			fieldname: "to_date",
			label: __("To Date"),
			fieldtype: "Date",
			default: erpnext.utils.get_fiscal_year(frappe.datetime.get_today(), true)[2],
		},
		{
			fieldname: 'company',
			label: __('Company'),
			fieldtype: 'Link',
			options: 'Company',
			default: frappe.defaults.get_user_default('company')
			},
		{
			fieldname: 'employee',
			label:__('Employee'),
			fieldtype: 'Link',
			options: 'Employee'
		},	
	]
};
