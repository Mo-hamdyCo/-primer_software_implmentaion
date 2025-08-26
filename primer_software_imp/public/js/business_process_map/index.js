import BusinessProcessMapVue from "./BusinessProcessMap.vue";
import { createApp } from "vue";

frappe.provide("frappe.ui");

frappe.ui.BusinessProcessMap = class {
	constructor({ wrapper }) {
		this.wrapper = wrapper;
		this.init();
	}

	init() {
		this.app = createApp(BusinessProcessMapVue);
		this.app.mount(this.wrapper.get(0));
	}
};
