app_name = "ckklt"
app_title = "CKKLT"
app_publisher = "Nhom CKKLT"
app_description = "Ung dung rieng do an CKKLT"
app_email = "dev@ckklt.local"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "ckklt",
# 		"logo": "/assets/ckklt/logo.png",
# 		"title": "CKKLT",
# 		"route": "/ckklt",
# 		"has_permission": "ckklt.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/ckklt/css/ckklt.css"
# app_include_js = "/assets/ckklt/js/ckklt.js"

# include js, css files in header of web template
# web_include_css = "/assets/ckklt/css/ckklt.css"
# web_include_js = "/assets/ckklt/js/ckklt.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "ckklt/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "ckklt/public/icons.svg"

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

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "ckklt.utils.jinja_methods",
# 	"filters": "ckklt.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "ckklt.install.before_install"
# after_install = "ckklt.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "ckklt.uninstall.before_uninstall"
# after_uninstall = "ckklt.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "ckklt.utils.before_app_install"
# after_app_install = "ckklt.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "ckklt.utils.before_app_uninstall"
# after_app_uninstall = "ckklt.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "ckklt.build.after_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "ckklt.notifications.get_notification_config"

# Awesome Bar
# -----------
# Extra search results: list of dicts with label, description, route, index.
# route: ["List", "ToDo"], "/desk/docs/some/page", or "https://example.com"
# awesomebar_search = ["ckklt.search.awesomebar_results"]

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

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"ckklt.tasks.all"
# 	],
# 	"daily": [
# 		"ckklt.tasks.daily"
# 	],
# 	"hourly": [
# 		"ckklt.tasks.hourly"
# 	],
# 	"weekly": [
# 		"ckklt.tasks.weekly"
# 	],
# 	"monthly": [
# 		"ckklt.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "ckklt.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "ckklt.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "ckklt.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "ckklt.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["ckklt.utils.before_request"]
# after_request = ["ckklt.utils.after_request"]

# Job Events
# ----------
# before_job = ["ckklt.utils.before_job"]
# after_job = ["ckklt.utils.after_job"]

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
# 	"ckklt.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []


from ckklt.quyen_fixtures import TEN_CUSTOM_DOCPERM

# Fixtures: cấu hình làm trên giao diện -> `bench --site ckklt.localhost export-fixtures --app ckklt`
# Doctype có trường `module` lọc theo module "CKKLT"; doctype không có thì lọc theo tiền tố tên "CKKLT"
# (đặt tên Workflow, Workflow State, Workflow Action Master, Role bắt đầu bằng "CKKLT").
fixtures = [
	{"dt": "Custom Field", "filters": [["module", "=", "CKKLT"]]},
	{"dt": "Property Setter", "filters": [["module", "=", "CKKLT"]]},
	{"dt": "Workflow", "filters": [["name", "like", "CKKLT%"]]},
	{"dt": "Workflow State", "filters": [["name", "like", "CKKLT%"]]},
	{"dt": "Workflow Action Master", "filters": [["name", "like", "CKKLT%"]]},
	{"dt": "Notification", "filters": [["module", "=", "CKKLT"]]},
	{"dt": "Role", "filters": [["name", "like", "CKKLT%"]]},
	{"dt": "Custom DocPerm", "filters": [["name", "in", TEN_CUSTOM_DOCPERM]]},  # chỉ quyền nhóm tự thêm (danh sách ở quyen_fixtures.py), bỏ quyền hrms tự sinh
	{"dt": "Report", "filters": [["module", "=", "CKKLT"], ["is_standard", "=", "No"]]},  # báo cáo chuẩn nằm thẳng trong app (ckklt/ckklt/report)
	{"dt": "Server Script", "filters": [["name", "like", "CKKLT%"]]},  # K6: trần tăng ca, tăng ca vào đơn, ngày có mặt (cần server_script_enabled)
]


# Mở rộng ERPNext không sửa mã gốc (đọc docs/4-trien-khai/03-anh-xa-doctype.md)
doctype_js = {"Quotation": "public/js/quotation.js"}

doc_events = {
	"Quotation": {"validate": "ckklt.bao_gia.tinh_lai_du_kien"},
	"Sales Order": {"on_submit": "ckklt.du_an.tu_tao_project"},
	"Item": {"validate": "ckklt.gia_thanh.cap_nhat_tu_item"},
	"Overtime Slip": {"validate": "ckklt.tang_ca.dat_gio_chuan"},
	"BOM": {
		"on_submit": "ckklt.gia_thanh.cap_nhat_tu_bom",
		"on_update_after_submit": "ckklt.gia_thanh.cap_nhat_tu_bom",
	},
}

# Job Card chia lô theo ngày xếp lịch theo giờ của lô (K2 C3.2)
extend_doctype_class = {"Work Order": ["ckklt.san_xuat.LenhSanXuatMixin"]}

scheduler_events = {"daily": ["ckklt.gia_thanh.cap_nhat_tat_ca"]}
