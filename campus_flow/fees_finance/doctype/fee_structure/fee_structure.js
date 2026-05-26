// Copyright (c) 2026, JC Siddarth and contributors
// For license information, please see license.txt

frappe.ui.form.on("Fee Structure", {
	refresh(frm) {
        frappe.db.get_single_value(
            "CampusFlow Setting",
            "academic_year"
        )
        .then((value) => {
            frm.set_value(
                "academic_year",
                value
            )
        })
	},
});