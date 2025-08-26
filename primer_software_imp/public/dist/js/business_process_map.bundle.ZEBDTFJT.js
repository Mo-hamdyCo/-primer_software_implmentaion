(() => {
  // ../primer_software_imp/primer_software_imp/public/js/business_process_map.bundle.js
  frappe.ui.BusinessProcessMap = class {
    constructor({ wrapper, page, customer, department }) {
      this.wrapper = wrapper;
      this.page = page;
      this.customer = customer;
      this.department = department;
      this.load();
    }
    async load() {
      const filters = { customer: this.customer };
      if (this.department)
        filters.department = this.department;
      const steps = await frappe.db.get_list("Business Process Digram", {
        filters,
        fields: ["name", "step_name", "next_step"],
        order_by: "idx asc"
      });
      console.log("\u{1F4CC} Steps loaded:", steps);
      this.render(steps);
    }
    render(steps) {
      let title = `Process Map: ${this.customer}`;
      if (this.department)
        title += ` / ${this.department}`;
      this.page.set_title(title);
      const diagram = `
    graph TD;
      A[Start] --> B[Plan];
      B --> C[Code];
      C --> D[Test];
      D --> E[Deploy];
  `;
      this.wrapper.html(`<div class="mermaid">${diagram}</div>`);
      if (window.mermaid) {
        mermaid.initialize({ startOnLoad: false });
        mermaid.init(void 0, this.wrapper.find(".mermaid").get(0));
      }
    }
    build_mermaid(steps) {
      const lines = ["graph TD;"];
      steps.forEach((step) => {
        lines.push(`${step.name}["${step.step_name}"]`);
        if (step.next_step) {
          lines.push(`${step.name} --> ${step.next_step}`);
        }
      });
      return lines.join("\n");
    }
  };
})();
//# sourceMappingURL=business_process_map.bundle.ZEBDTFJT.js.map
