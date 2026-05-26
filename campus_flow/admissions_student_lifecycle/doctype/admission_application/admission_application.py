# Copyright (c) 2026, JC Siddarth and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class AdmissionApplication(Document):
    def validate(self):
        # name field validation
        if not self.student_name.replace(" ","").isalpha():
            frappe.throw("Name should contian only letters")
        
        # age field validation
        if self.age and int(self.age) > 18:
            frappe.throw("Age exceeds")

        # pincode field validation       
        if self.pincode and int(self.pincode) > 6:
            frappe.throw("Pincode must be 6 digits")
        
        # overall percentage field validation
        if (self.overall_percentage and int(self.overall_percentage) > 100) or (self.overall_percentage and int(self.overall_percentage) < 0): 
            frappe.throw("Percentage should be in between 1 to 100")

        # email validation
        if frappe.db.exists("Admission Application", {"email": self.email, "name":["!=", self.name]}):
            frappe.throw("Email already exist")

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
        if self.workflow_state in ["Approved", "Rejected"]:

            frappe.enqueue(
                "campus_flow.tasks.send_confirmation_email",
                queue = "short",
                doc_name = self.name,
                enqueue_after_commit = True
            )