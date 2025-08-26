app_name = "primer_software_imp"
app_title = "Primer Software Impl"
app_publisher = "M.hmady"
app_description = "Application To Help In Implemntaion Cycle"
app_email = "mohamedhamdy2539@gmail.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "primer_software_imp",
# 		"logo": "/assets/primer_software_imp/logo.png",
# 		"title": "Primer Software Impl",
# 		"route": "/primer_software_imp",
# 		"has_permission": "primer_software_imp.api.permission.has_app_permission"
# 	}
# ]
fixtures = [
    {
        "dt": "Custom Field",
        "filters": [
            ["dt", "=", "Employee"]
        ]
    },
    {
        "dt": "Property Setter",
        "filters": [
            ["doc_type", "=", "Employee"]
        ]
    }
]


# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/primer_software_imp/css/primer_software_imp.css"
app_include_js = "/assets/primer_software_imp/js/business_process_map.bundle.js"

# include js, css files in header of web template
# web_include_css = "/assets/primer_software_imp/css/primer_software_imp.css"
# web_include_js = "/assets/primer_software_imp/js/primer_software_imp.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "primer_software_imp/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}
page_js = {"business-process-map": "public/js/business_process_map/index.js"}


# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "primer_software_imp/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "primer_software_imp.utils.jinja_methods",
# 	"filters": "primer_software_imp.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "primer_software_imp.install.before_install"
# after_install = "primer_software_imp.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "primer_software_imp.uninstall.before_uninstall"
# after_uninstall = "primer_software_imp.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "primer_software_imp.utils.before_app_install"
# after_app_install = "primer_software_imp.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "primer_software_imp.utils.before_app_uninstall"
# after_app_uninstall = "primer_software_imp.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "primer_software_imp.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

#doc_events = {
   # "Agenda - MeetsMang": {
    #    "after_insert": "primer_software_imp.primer_software_impl.doctype.agenda___meetsmang.agenda___meetsmang.update_parent_project",
     #   "on_update": "primer_software_imp.primer_software_impl.doctype.agenda___meetsmang.agenda___meetsmang.update_parent_project",
      #  "on_trash": "primer_software_imp.primer_software_impl.doctype.agenda___meetsmang.agenda___meetsmang.update_parent_project",
    #}
#}




# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"primer_software_imp.tasks.all"
# 	],
# 	"daily": [
# 		"primer_software_imp.tasks.daily"
# 	],
# 	"hourly": [
# 		"primer_software_imp.tasks.hourly"
# 	],
# 	"weekly": [
# 		"primer_software_imp.tasks.weekly"
# 	],
# 	"monthly": [
# 		"primer_software_imp.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "primer_software_imp.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "primer_software_imp.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "primer_software_imp.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["primer_software_imp.utils.before_request"]
# after_request = ["primer_software_imp.utils.after_request"]

# Job Events
# ----------
# before_job = ["primer_software_imp.utils.before_job"]
# after_job = ["primer_software_imp.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"primer_software_imp.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }
