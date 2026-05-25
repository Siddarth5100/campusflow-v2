# background jobs/ enqueue tasks/ scheduled jobs => background work

import frappe

# once the workflow state got approved/rejected will send email confirmation
def send_confirmation_email(doc_name):
    doc = frappe.get_doc(
        "Admission Application",
        doc_name
    )

    if doc.workflow_state in ["Approved", "Rejected"]:

        frappe.sendmail(
            recipients = doc.email,
            subject = f"Application status ID: {doc.name}",
            message =  f"""
            Hello {doc.father_name},
            Your admission application ID: {doc.name}, got: {doc.workflow_state} 
        """
        )