
# agents/troubleshooting_agent.py

def get_troubleshooting_steps(category):

    troubleshooting_db = {

        "VPN": [
            "Can you access the internet?",
            "Have you updated your VPN credentials?",
            "Are you using the latest VPN client version?",
            "Please restart the VPN client and try again."
        ],

        "Password": [
            "Did you recently change your password?",
            "Is your account locked?",
            "Please reset your password and try again."
        ],

        "Email": [
            "Can you send emails?",
            "Can you receive emails?",
            "Please restart Outlook and try again."
        ],

        "Printer": [
            "Is the printer powered on?",
            "Check printer cable or network connection.",
            "Restart the printer.",
            "Try printing a test page."
        ],

        "WiFi": [
            "Check if Wi-Fi is enabled.",
            "Restart the router.",
            "Reconnect to the Wi-Fi network.",
            "Verify internet connectivity."
        ],

        "Server": [
            "Can you access other network resources?",
            "Is the file server reachable on the network?",
            "Are other employees experiencing the same issue?",
            "Can you access the server using its network address?",
            "Verify that the shared folder path is correct.",
            "Check whether your account has permission to access the shared folder.",
            "Check server availability and file-sharing service status.",
            "Escalate to the server administrator if the issue continues."
        ],

        "Hardware": [
            "Is your laptop connected to the power adapter?",
            "Does the laptop become slow immediately after startup?",
            "Are multiple applications running at the same time?",
            "Is the laptop overheating?",
            "How much free disk space is available?",
            "Check CPU and memory usage in Task Manager.",
            "Restart the laptop and check whether performance improves.",
            "Check for pending operating system and driver updates.",
            "Run the manufacturer's hardware diagnostic tool.",
            "Contact the IT support team if the problem continues."
        ]
    }

    return {
        "category": category,
        "troubleshooting_steps": troubleshooting_db.get(
            category,
            ["No troubleshooting steps found."]
        )
    }


# Optional alias for compatibility with older code
def troubleshoot_issue(category):
    return get_troubleshooting_steps(category)
