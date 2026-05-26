// Copyright (c) 2026, JC Siddarth and contributors
// For license information, please see license.txt

// update academic year automatically from db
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

// auto calculate amount
frappe.ui.form.on("Fee Component", {
    amount(frm, cdt, cdn) {
        let total = 0;
        frm.doc.components.forEach((row) => {
            total += row.amount || 0;
        })
        frm.set_value(
            "total_amount",
            total
        )
    },
    components_remove(frm) {
        let total = 0;
        frm.doc.components.forEach((row) => {
            total += row.amount || 0;
        })
        frm.set_value(
            "total_amount",
            total
        )
    }
})