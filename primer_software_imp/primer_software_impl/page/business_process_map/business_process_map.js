frappe.pages["business-process-map"].on_page_load = function (wrapper) {
	frappe.ui.make_app_page({
		parent: wrapper,
		title: __("Business Process Map"),
		single_column: true,
	});

	if (frappe.boot.developer_mode) {
		frappe.hot_update = frappe.hot_update || [];
		frappe.hot_update.push(() => load_business_process_map(wrapper));
	}
};

frappe.pages["business-process-map"].on_page_show = function (wrapper) {
	load_business_process_map(wrapper);
};

function load_business_process_map(wrapper) {
	let $parent = $(wrapper).find(".layout-main-section");
	$parent.empty();

	frappe.require("business_process_map.bundle.js").then(() => {
		new frappe.ui.BusinessProcessMap({
			wrapper: $parent,
			page: wrapper.page,
		});
	});
}
