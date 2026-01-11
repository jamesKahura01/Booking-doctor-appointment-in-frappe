// Copyright (c) 2026, jk and contributors
// For license information, please see license.txt

frappe.ui.form.on("Appointments", {
	refresh(frm) {
        frm.set_query("shift",(doc) =>{
            return {
                filters: {
                    "clinic": doc.clinic
                    
                }

            }
        })

 	},
 });
