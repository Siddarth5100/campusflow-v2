# Copyright (c) 2026, JC Siddarth and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class AdmissionApplication(Document):
    def after_insert(self):
    	# admission application confirmation mail
        frappe.sendmail(
            recipients = self.email,
            subject = f"Admission Application Received: {self.name}",
            message = f"""
        Hello {self.father_name},<br><br>
        &nbsp;We received your admission application, Admission Id: {self.name}<br><br>
        &nbsp;Once verified, will revert back
        """
        )

    def on_submit(self):
        # admission application status mail
        frappe.enqueue(
            "campusflow.tasks.send_confirmation_email",
            queue = "short",
            doc_name = self.name,
            enqueue_after_commit = True
        )